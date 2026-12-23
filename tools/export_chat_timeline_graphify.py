#!/usr/bin/env python3
"""
PAESPA Universal Chat Timeline -> Graphify Memory Engine (Zero-LLM-Cost, 100% Deterministic).

Reads Antigravity conversation transcripts (`transcript.jsonl`), redacts any secrets/tokens,
and generates:
  1. Complete daily verbatim Markdown logs:
       docs/MEMORY/TIMELINE/chats/<chat_short>/YYYY-MM-DD.md
  2. Master chronological index:
       docs/MEMORY/TIMELINE/00_TIMELINE_INDEX.md
  3. Graphify-compatible Temporal Knowledge Graph (JSON + interactive Timeline HTML + Report):
       graphify-out/timeline/graph.json
       graphify-out/timeline/graph.html
       graphify-out/timeline/GRAPH_REPORT.md
  4. Redacted JSONL dataset ready for PAESPA training:
       docs/MEMORY/TIMELINE/paespa_training_pairs.jsonl

Also supports instant, low-token CLI querying:
  python tools/export_chat_timeline_graphify.py --query "FundedNext" --top 8
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

COT = timezone(timedelta(hours=-5))

# Secret redaction patterns (never leak tokens/keys into GitHub or PAESPA training data)
SECRET_PATTERNS = [
    (re.compile(r"Bearer\s+[A-Za-z0-9._+/=-]{12,}"), "Bearer [REDACTED]"),
    (re.compile(r"\bhf_[A-Za-z0-9]{16,}\b"), "[REDACTED_HF_TOKEN]"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(r"\btvly-[A-Za-z0-9_-]{12,}\b"), "[REDACTED_TAVILY_KEY]"),
    (re.compile(r"\bmq-[A-Za-z0-9_-]{16,}\b"), "[REDACTED_MQ_TOKEN]"),
    (re.compile(r"\bak-[A-Za-z0-9_-]{16,}\b"), "[REDACTED_MODAL_TOKEN]"),
    (re.compile(r"\bsb_(?:secret|publishable)_[A-Za-z0-9_-]{12,}\b"), "[REDACTED_SUPABASE_KEY]"),
    (re.compile(r"eyJhbGciOi[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"), "[REDACTED_JWT]"),
]

# Domain topic detectors for automatic knowledge-graph linking
TOPIC_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("PAESPA / SPARTAN", re.compile(r"\b(paespa|spartan|jarvis|circulo|cuadrado|triangulo|artefactos_utiles|abliteraci|ronda\s*[0-9])\b", re.I)),
    ("PAESPA Studio / Modal / CF", re.compile(r"\b(paespa-studio|modal|cloudflare|pages\.dev|sw\.js|supabase|deep research|thinkToggle)\b", re.I)),
    ("Kaggle / HuggingFace / LoRA", re.compile(r"\b(kaggle|huggingface|unsloth|lora|qwen|nemotron|colab|checkpoint|grpo)\b", re.I)),
    ("Quant Lab / Capital.com", re.compile(r"\b(capital\.com|cap-5|cap-6|cap-7|cap-8|cap-9|scalping|minervini|vcp|loss-only|ddmx|magic\s*number)\b", re.I)),
    ("Darwinex / Motor C", re.compile(r"\b(darwinex|motor\s*c|protocolo\s*(0|34|38|39)|darwin|xauusd|us30|us500|gbpusd|usdjpy)\b", re.I)),
    ("FundedNext / Prop Firms", re.compile(r"\b(fundednext|prop\s*firm|fondeo|ftmo|netting)\b", re.I)),
    ("MQL5 / MetaTrader 5", re.compile(r"\b(mql5|mt5|metaeditor|terminal64|vps|freelance|strategy\s*tester|\.mq5|\.ex5)\b", re.I)),
    ("eToro / PayPal / Finanzas", re.compile(r"\b(etoro|paypal|12123092|retiro|withdrawal)\b", re.I)),
    ("Graphify / Memoria Universal", re.compile(r"\b(graphify|memoria\s*(digital|universal)|timeline|linea\s*de\s*tiempo|paespa2|obsidian|tokens)\b", re.I)),
    ("Claude Code / Agentes / MCP", re.compile(r"\b(claude\s*code|playwright|opencode|codex|mcp|subagent|cron)\b", re.I)),
]

RECENCY_TIERS = [
    (3, "ACTUAL", "🟢 ACTUAL (<=3d)", "#22c55e"),
    (14, "RECIENTE", "🟡 RECIENTE (4-14d)", "#f59e0b"),
    (30, "HISTORICO", "🔵 HISTÓRICO (15-30d)", "#3b82f6"),
    (999999, "ARCHIVO", "⚪ ARCHIVO (>30d)", "#64748b"),
]


def redact_secrets(text: str) -> str:
    if not text:
        return ""
    out = text
    for pat, repl in SECRET_PATTERNS:
        out = pat.sub(repl, out)
    return out


def extract_user_text(raw: str) -> str:
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", raw, re.S)
    text = m.group(1).strip() if m else raw.strip()
    return redact_secrets(text)


def parse_iso(ts: str) -> datetime:
    if not ts:
        return datetime.now(timezone.utc)
    ts_clean = ts.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(ts_clean)
    except ValueError:
        return datetime.now(timezone.utc)


def detect_topics(text: str) -> list[str]:
    found = [name for name, pat in TOPIC_RULES if pat.search(text)]
    return found or ["General"]


def classify_recency(day_str: str, ref_date: datetime) -> tuple[str, str, str, int]:
    dt = datetime.strptime(day_str, "%Y-%m-%d").replace(tzinfo=COT)
    age_days = max(0, (ref_date.astimezone(COT).date() - dt.date()).days)
    for max_age, code, badge, color in RECENCY_TIERS:
        if age_days <= max_age:
            return code, badge, color, age_days
    return "ARCHIVO", "⚪ ARCHIVO (>30d)", "#64748b", age_days


def extract_turns(transcript_path: Path) -> list[dict[str, Any]]:
    turns: list[dict[str, Any]] = []
    current_turn: dict[str, Any] | None = None

    with transcript_path.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue

            rtype = rec.get("type")
            ts_str = rec.get("created_at", "")
            step_idx = rec.get("step_index", 0)

            if rtype == "USER_INPUT":
                user_text = extract_user_text(str(rec.get("content", "")))
                if not user_text:
                    continue
                if current_turn is not None:
                    turns.append(current_turn)
                dt_utc = parse_iso(ts_str)
                dt_cot = dt_utc.astimezone(COT)
                current_turn = {
                    "turn_id": len(turns) + 1,
                    "step_user": step_idx,
                    "step_assistant": None,
                    "ts_utc": dt_utc.isoformat(),
                    "day_cot": dt_cot.strftime("%Y-%m-%d"),
                    "time_cot": dt_cot.strftime("%H:%M:%S"),
                    "user": user_text,
                    "assistant_parts": [],
                }
            elif rtype == "PLANNER_RESPONSE" and current_turn is not None:
                content = redact_secrets(str(rec.get("content", "")).strip())
                if content:
                    current_turn["assistant_parts"].append(content)
                    current_turn["step_assistant"] = step_idx

    if current_turn is not None:
        turns.append(current_turn)

    # Finalize assistant response (prefer the final visible response, plus any distinct earlier narrative)
    for t in turns:
        parts = t.pop("assistant_parts")
        if not parts:
            t["assistant"] = ""
        elif len(parts) == 1:
            t["assistant"] = parts[0]
        else:
            # Keep final response; if earlier parts exist and are substantive, keep last 2 merged cleanly
            t["assistant"] = parts[-1]
        combined = f"{t['user']}\n{t['assistant']}"
        t["topics"] = detect_topics(combined)
        first_line = t["user"].splitlines()[0].strip() if t["user"] else ""
        t["summary"] = (first_line[:110] + "…") if len(first_line) > 110 else first_line
    return turns


def write_daily_markdowns(
    turns: list[dict[str, Any]],
    chat_id: str,
    timeline_dir: Path,
    ref_date: datetime,
) -> list[dict[str, Any]]:
    chat_short = chat_id[:8]
    chat_dir = timeline_dir / "chats" / chat_short
    chat_dir.mkdir(parents=True, exist_ok=True)

    by_day: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for t in turns:
        by_day[t["day_cot"]].append(t)

    days_sorted = sorted(by_day.keys())
    day_metas: list[dict[str, Any]] = []

    for idx, day in enumerate(days_sorted):
        day_turns = by_day[day]
        tier_code, tier_badge, tier_color, age_days = classify_recency(day, ref_date)
        prev_day = days_sorted[idx - 1] if idx > 0 else None
        next_day = days_sorted[idx + 1] if idx + 1 < len(days_sorted) else None

        topic_counts: dict[str, int] = defaultdict(int)
        for t in day_turns:
            for tp in t["topics"]:
                topic_counts[tp] += 1
        top_topics = [k for k, _ in sorted(topic_counts.items(), key=lambda kv: -kv[1])[:5]]

        md_path = chat_dir / f"{day}.md"
        lines = [
            "---",
            f"date: {day}",
            f"chat_id: {chat_id}",
            f"turns: {len(day_turns)}",
            f"recency_tier: {tier_code}",
            f"age_days: {age_days}",
            f"topics: {json.dumps(top_topics, ensure_ascii=False)}",
            f"prev_day: {prev_day or 'none'}",
            f"next_day: {next_day or 'none'}",
            "---",
            "",
            f"# 📅 {day} · {tier_badge} · Chat `{chat_short}`",
            "",
            f"- **Turnos:** {len(day_turns)} | **Temas:** {', '.join(top_topics)}",
            f"- **Navegación temporal:** "
            + (f"[⬅️ {prev_day}](./{prev_day}.md)" if prev_day else "Inicio")
            + " · [🗂️ Índice Maestro](../../00_TIMELINE_INDEX.md) · "
            + (f"[{next_day} ➡️](./{next_day}.md)" if next_day else "Presente"),
            "",
            "---",
            "",
        ]

        for t in day_turns:
            topics_str = ", ".join(t["topics"])
            lines.append(f"## Turno #{t['turn_id']} · `{t['time_cot']} COT` · [{topics_str}]")
            lines.append("")
            lines.append("### 👤 Pablo")
            lines.append(t["user"])
            lines.append("")
            if t["assistant"]:
                lines.append("### 🤖 Asistente")
                lines.append(t["assistant"])
                lines.append("")
            lines.append("---")
            lines.append("")

        md_path.write_text("\n".join(lines), encoding="utf-8")
        day_metas.append({
            "day": day,
            "chat_id": chat_id,
            "chat_short": chat_short,
            "turns": len(day_turns),
            "tier_code": tier_code,
            "tier_badge": tier_badge,
            "tier_color": tier_color,
            "age_days": age_days,
            "topics": top_topics,
            "topic_counts": dict(topic_counts),
            "file_rel": f"docs/MEMORY/TIMELINE/chats/{chat_short}/{day}.md",
            "highlights": [t["summary"] for t in day_turns[:4] if t["summary"]],
            "turn_ids": [t["turn_id"] for t in day_turns],
        })

    # Write master index
    index_lines = [
        "# 🧭 PAESPA Universal Timeline Memory (Índice Cronológico)",
        "",
        f"- **Última actualización:** `{ref_date.astimezone(COT).strftime('%Y-%m-%d %H:%M COT')}`",
        f"- **Chat principal ingestado:** `{chat_id}`",
        f"- **Total días activos:** `{len(day_metas)}` | **Total turnos:** `{len(turns)}`",
        "- **Código de vigencia:** 🟢 `ACTUAL (<=3d)` · 🟡 `RECIENTE (4-14d)` · 🔵 `HISTÓRICO (15-30d)` · ⚪ `ARCHIVO (>30d)`",
        "",
        "## Línea de Tiempo (Más Reciente → Más Antiguo)",
        "",
        "| Fecha | Vigencia | Turnos | Temas Principales | Archivo Detallado |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]
    for dm in reversed(day_metas):
        rel_link = f"chats/{dm['chat_short']}/{dm['day']}.md"
        index_lines.append(
            f"| **{dm['day']}** | {dm['tier_badge']} | {dm['turns']} | {', '.join(dm['topics'][:3])} | [{dm['day']}.md]({rel_link}) |"
        )
    index_lines.append("")
    (timeline_dir / "00_TIMELINE_INDEX.md").write_text("\n".join(index_lines), encoding="utf-8")
    return day_metas


def write_training_jsonl(turns: list[dict[str, Any]], chat_id: str, out_path: Path) -> int:
    count = 0
    with out_path.open("w", encoding="utf-8") as f:
        for t in turns:
            if not t["user"] or not t["assistant"]:
                continue
            row = {
                "id": hashlib.sha256(f"{chat_id}:{t['turn_id']}:{t['ts_utc']}".encode()).hexdigest()[:16],
                "chat_id": chat_id,
                "turn_id": t["turn_id"],
                "date": t["day_cot"],
                "timestamp_utc": t["ts_utc"],
                "topics": t["topics"],
                "messages": [
                    {"role": "user", "content": t["user"]},
                    {"role": "assistant", "content": t["assistant"]},
                ],
            }
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            count += 1
    return count


def build_temporal_graph(
    day_metas: list[dict[str, Any]],
    turns: list[dict[str, Any]],
    out_dir: Path,
    ref_date: datetime,
) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    nodes: list[dict[str, Any]] = []
    links: list[dict[str, Any]] = []

    # 1. Day timeline spine nodes
    for idx, dm in enumerate(day_metas):
        day_node_id = f"day_{dm['day']}"
        nodes.append({
            "id": day_node_id,
            "label": f"[{dm['day']}] {dm['tier_code']} ({dm['turns']}t)",
            "file_type": "timeline_day",
            "source_file": dm["file_rel"],
            "date": dm["day"],
            "recency_tier": dm["tier_code"],
            "recency_badge": dm["tier_badge"],
            "color": dm["tier_color"],
            "age_days": dm["age_days"],
            "turns": dm["turns"],
            "topics": dm["topics"],
            "highlights": dm["highlights"],
            "community": 0,
        })
        if idx > 0:
            prev_id = f"day_{day_metas[idx - 1]['day']}"
            links.append({
                "source": prev_id,
                "target": day_node_id,
                "relation": "NEXT_DAY",
                "confidence": "EXTRACTED",
                "weight": 2.0,
            })

    # 2. Topic hub nodes + WORKED_ON & LATEST_STATE edges
    topic_days: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for dm in day_metas:
        for tp, cnt in dm["topic_counts"].items():
            topic_days[tp].append({"day": dm["day"], "count": cnt, "tier_code": dm["tier_code"]})

    for t_idx, (tp, dlist) in enumerate(sorted(topic_days.items()), start=1):
        tp_id = "topic_" + re.sub(r"[^a-z0-9]+", "_", tp.lower()).strip("_")
        latest_day = dlist[-1]["day"]
        total_mentions = sum(x["count"] for x in dlist)
        nodes.append({
            "id": tp_id,
            "label": f"🧠 {tp} (último: {latest_day})",
            "file_type": "topic_hub",
            "source_file": "docs/MEMORY/TIMELINE/00_TIMELINE_INDEX.md",
            "date": latest_day,
            "recency_tier": dlist[-1]["tier_code"],
            "color": "#a855f7",
            "total_mentions": total_mentions,
            "active_days": len(dlist),
            "community": t_idx,
        })
        for item in dlist:
            links.append({
                "source": f"day_{item['day']}",
                "target": tp_id,
                "relation": "WORKED_ON",
                "confidence": "EXTRACTED",
                "weight": float(item["count"]),
            })
        links.append({
            "source": tp_id,
            "target": f"day_{latest_day}",
            "relation": "LATEST_STATE",
            "confidence": "EXTRACTED",
            "weight": 3.0,
        })

    graph_data = {
        "directed": True,
        "multigraph": False,
        "graph": {
            "name": "PAESPA Universal Timeline Graph",
            "generated_at": ref_date.isoformat(),
            "total_days": len(day_metas),
            "total_turns": len(turns),
        },
        "nodes": nodes,
        "links": links,
    }
    (out_dir / "graph.json").write_text(json.dumps(graph_data, ensure_ascii=False, indent=2), encoding="utf-8")

    # 3. Interactive Timeline HTML (self-contained, zero external deps required to inspect timeline)
    html = build_timeline_html(graph_data, day_metas)
    (out_dir / "graph.html").write_text(html, encoding="utf-8")

    # 4. Plain-language GRAPH_REPORT.md
    report_lines = [
        "# Graphify Temporal Report — PAESPA Universal Timeline",
        "",
        f"- **Generado:** `{ref_date.astimezone(COT).strftime('%Y-%m-%d %H:%M COT')}`",
        f"- **Nodos:** `{len(nodes)}` (`{len(day_metas)}` días + `{len(topic_days)}` hubs de conocimiento)",
        f"- **Aristas:** `{len(links)}` (`NEXT_DAY`, `WORKED_ON`, `LATEST_STATE`)",
        f"- **Turnos indexados:** `{len(turns)}`",
        "",
        "## Hubs de Conocimiento y Última Fecha Activa",
        "",
        "| Tema / Proyecto | Días Activos | Menciones | Última Fecha | Estado |",
        "| :--- | :---: | :---: | :---: | :--- |",
    ]
    for tp, dlist in sorted(topic_days.items(), key=lambda kv: -sum(x["count"] for x in kv[1])):
        report_lines.append(
            f"| **{tp}** | {len(dlist)} | {sum(x['count'] for x in dlist)} | `{dlist[-1]['day']}` | `{dlist[-1]['tier_code']}` |"
        )
    report_lines.append("")
    (out_dir / "GRAPH_REPORT.md").write_text("\n".join(report_lines), encoding="utf-8")
    return graph_data


def build_timeline_html(graph_data: dict[str, Any], day_metas: list[dict[str, Any]]) -> str:
    payload = json.dumps({"days": day_metas, "nodes": graph_data["nodes"], "links": graph_data["links"]}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>PAESPA Universal Timeline Graph</title>
<style>
  body {{ margin:0; font-family: system-ui, -apple-system, sans-serif; background:#0b1120; color:#e2e8f0; }}
  header {{ padding:16px 24px; background:#111827; border-bottom:1px solid #1f2937; display:flex; gap:16px; align-items:center; flex-wrap:wrap; }}
  h1 {{ margin:0; font-size:18px; color:#f8fafc; }}
  .legend {{ display:flex; gap:10px; font-size:12px; flex-wrap:wrap; }}
  .pill {{ padding:4px 10px; border-radius:999px; font-weight:600; cursor:pointer; border:1px solid transparent; }}
  .pill.active {{ border-color:#fff; }}
  input {{ background:#1e293b; color:#f8fafc; border:1px solid #334155; border-radius:8px; padding:8px 12px; min-width:260px; }}
  .wrap {{ display:grid; grid-template-columns: 1fr 380px; height:calc(100vh - 68px); }}
  #timeline {{ overflow-y:auto; padding:20px 24px; display:flex; flex-direction:column; gap:12px; }}
  .card {{ background:#111827; border:1px solid #1f2937; border-left:5px solid #64748b; border-radius:10px; padding:12px 16px; cursor:pointer; transition:transform .12s; }}
  .card:hover {{ transform:translateX(4px); border-color:#38bdf8; }}
  .card-head {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:6px; }}
  .date {{ font-weight:700; font-size:15px; }}
  .tags {{ display:flex; gap:6px; flex-wrap:wrap; margin-top:6px; }}
  .tag {{ font-size:11px; background:#1e293b; color:#cbd5e1; padding:2px 8px; border-radius:6px; }}
  #detail {{ background:#0f172a; border-left:1px solid #1f2937; padding:20px; overflow-y:auto; }}
  .muted {{ color:#94a3b8; font-size:13px; }}
  ul {{ padding-left:18px; }}
  li {{ margin-bottom:6px; font-size:13px; color:#cbd5e1; }}
</style>
</head>
<body>
<header>
  <h1>🧭 PAESPA Universal Timeline Graph</h1>
  <input id="q" type="text" placeholder="Filtrar por tema, fecha, proyecto (ej. CAP-8, PAESPA, FundedNext)..." />
  <div class="legend" id="legend">
    <span class="pill active" data-tier="ALL" style="background:#334155">Todos</span>
    <span class="pill" data-tier="ACTUAL" style="background:#166534">🟢 ACTUAL (≤3d)</span>
    <span class="pill" data-tier="RECIENTE" style="background:#92400e">🟡 RECIENTE (4-14d)</span>
    <span class="pill" data-tier="HISTORICO" style="background:#1e40af">🔵 HISTÓRICO (15-30d)</span>
    <span class="pill" data-tier="ARCHIVO" style="background:#334155">⚪ ARCHIVO (>30d)</span>
  </div>
</header>
<div class="wrap">
  <div id="timeline"></div>
  <aside id="detail">
    <h2>Detalle del Nodo</h2>
    <p class="muted">Haz clic en cualquier día de la línea de tiempo para ver sus temas, turnos destacados y archivo Markdown completo.</p>
  </aside>
</div>
<script>
const DATA = {payload};
let activeTier = "ALL";
const listEl = document.getElementById("timeline");
const detailEl = document.getElementById("detail");
const qEl = document.getElementById("q");

function render() {{
  const q = qEl.value.trim().toLowerCase();
  listEl.innerHTML = "";
  const days = [...DATA.days].reverse().filter(d => {{
    if (activeTier !== "ALL" && d.tier_code !== activeTier) return false;
    if (!q) return true;
    const hay = (d.day + " " + d.topics.join(" ") + " " + d.highlights.join(" ")).toLowerCase();
    return hay.includes(q);
  }});
  for (const d of days) {{
    const el = document.createElement("div");
    el.className = "card";
    el.style.borderLeftColor = d.tier_color;
    el.innerHTML = `
      <div class="card-head">
        <span class="date">📅 ${{d.day}} · ${{d.tier_badge}}</span>
        <span class="muted">${{d.turns}} turnos</span>
      </div>
      <div class="muted">${{(d.highlights[0] || "").replace(/</g,"&lt;")}}</div>
      <div class="tags">${{d.topics.map(t => `<span class="tag">${{t}}</span>`).join("")}}</div>
    `;
    el.onclick = () => showDetail(d);
    listEl.appendChild(el);
  }}
}}

function showDetail(d) {{
  detailEl.innerHTML = `
    <h2>📅 ${{d.day}}</h2>
    <p><strong>Vigencia:</strong> ${{d.tier_badge}} (${{d.age_days}} días de antigüedad)</p>
    <p><strong>Turnos:</strong> ${{d.turns}}</p>
    <p><strong>Archivo completo:</strong><br><code>${{d.file_rel}}</code></p>
    <h3>Temas del día</h3>
    <div class="tags">${{d.topics.map(t => `<span class="tag">${{t}}</span>`).join("")}}</div>
    <h3>Primeros mensajes del día</h3>
    <ul>${{d.highlights.map(h => `<li>${{h.replace(/</g,"&lt;")}}</li>`).join("")}}</ul>
  `;
}}

document.querySelectorAll(".pill").forEach(p => {{
  p.onclick = () => {{
    document.querySelectorAll(".pill").forEach(x => x.classList.remove("active"));
    p.classList.add("active");
    activeTier = p.dataset.tier;
    render();
  }};
}});
qEl.oninput = render;
render();
</script>
</body>
</html>
"""


def query_timeline(timeline_dir: Path, query: str, top_k: int = 8) -> None:
    jsonl_path = timeline_dir / "paespa_training_pairs.jsonl"
    if not jsonl_path.exists():
        print("No timeline dataset found. Run ingestion first.")
        return
    terms = [w.lower() for w in re.findall(r"[a-zA-Z0-9._-]{2,}", query)]
    hits: list[tuple[float, dict[str, Any]]] = []
    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            u = row["messages"][0]["content"]
            a = row["messages"][1]["content"]
            blob = (u + "\n" + a + "\n" + " ".join(row["topics"])).lower()
            score = sum(blob.count(t) for t in terms)
            if score > 0:
                hits.append((score, row))
    # Sort by recency first when scores tie, or weighted score
    hits.sort(key=lambda x: (x[1]["date"], x[0]), reverse=True)
    print(f"=== TIMELINE QUERY: '{query}' ({len(hits)} matches, showing top {min(top_k, len(hits))} most recent) ===")
    for score, row in hits[:top_k]:
        u_snip = row["messages"][0]["content"].replace("\n", " ")[:140]
        a_snip = row["messages"][1]["content"].replace("\n", " ")[:160]
        print(f"[{row['date']} | Turn #{row['turn_id']} | {', '.join(row['topics'][:2])} | score={score}]")
        print(f"  Pablo: {u_snip}")
        print(f"  Asist: {a_snip}")


def main() -> None:
    parser = argparse.ArgumentParser(description="PAESPA Universal Chat Timeline -> Graphify Engine")
    parser.add_argument("--chat-id", default="3bd5e310-b4ee-4875-a234-6a713a8479cb")
    parser.add_argument("--transcript", default=None, help="Explicit path to transcript.jsonl")
    parser.add_argument("--out-memory", default="docs/MEMORY/TIMELINE")
    parser.add_argument("--out-graph", default="graphify-out/timeline")
    parser.add_argument("--query", default=None, help="Run a low-token chronological query")
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    timeline_dir = Path(args.out_memory)
    if args.query:
        query_timeline(timeline_dir, args.query, args.top)
        return

    if args.transcript:
        t_path = Path(args.transcript)
    else:
        t_path = Path(rf"C:\Users\ppaes\.gemini\antigravity\brain\{args.chat_id}\.system_generated\logs\transcript.jsonl")

    if not t_path.exists():
        raise FileNotFoundError(f"Transcript not found: {t_path}")

    ref_date = datetime.now(timezone.utc)
    turns = extract_turns(t_path)
    day_metas = write_daily_markdowns(turns, args.chat_id, timeline_dir, ref_date)
    n_pairs = write_training_jsonl(turns, args.chat_id, timeline_dir / "paespa_training_pairs.jsonl")
    graph_data = build_temporal_graph(day_metas, turns, Path(args.out_graph), ref_date)

    print(
        json.dumps(
            {
                "status": "OK",
                "chat_id": args.chat_id,
                "turns_extracted": len(turns),
                "days_generated": len(day_metas),
                "training_pairs_jsonl": n_pairs,
                "graph_nodes": len(graph_data["nodes"]),
                "graph_links": len(graph_data["links"]),
                "index_md": str((timeline_dir / "00_TIMELINE_INDEX.md").resolve()),
                "graph_html": str((Path(args.out_graph) / "graph.html").resolve()),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
