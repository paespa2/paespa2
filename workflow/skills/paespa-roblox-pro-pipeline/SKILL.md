---
name: paespa-roblox-pro-pipeline
description: >-
  Portable professional Roblox game-dev standard (2D Orthographic or 3D
  stylized). Enforces 2026 engine APIs (Input Action System, Server Authority,
  Audio API, ConfigService, AnalyticsService), real art pipelines (Blender/CAD
  GLB via rbx-import-asset, generate_scene, rigged avatars & animations), Game
  Feel before content, and mobile/4G QA before publishing.
---

# Skill: Professional Roblox Game-Dev Pipeline (`paespa-roblox-pro-pipeline`)

## Core Rule (Zero Cube Prototypes)
Always run `get_best_practices` and load matching official Roblox Studio MCP skills before writing gameplay code. Never ship dark `Part` boxes with legacy APIs.

## 6 Production Quality Gates
1. **Modern Engine APIs:** `Input Action System` (`rbx-input-action-system`), `Server Authority` (`rbx-server-authority`), modern `Audio API` (`AudioPlayer`/`AudioEmitter`/`Wire`), native `Orthographic Camera` for 2D/isometric, `ConfigService`, `AnalyticsService`, and `open_cloud_invoke`.
2. **Engineering Hygiene:** Modular `.luau` files on disk via **Rojo + Git** with unit tests (`rbx-unit-test`).
3. **Cohesive Art & Live Characters:** Combine `generate_scene`, `Terrain`, `search_asset`/`insert_asset`, **Blender/CAD `.glb`/`.fbx`** (`rbx-import-asset`), and rigged animated characters (`generate_avatar`, `rbx-generate-animation`). 100% original IP (zero DMCA).
4. **Game Feel ("Juice") First:** Polish 1 arena + 1 core verb (spring camera shake, FOV kick, spatial audio, particles, hit-stop) until the first 10 seconds feel addictive before adding more content.
5. **Studio QA:** Verify mobile layout (`rbx-device-simulator-lua`), 4G latency (`rbx-network-simulator`), and scene/memory health (`rbx-scene-analysis`, `rbx-perf-profiling`).
6. **Causal Versioning:** Track every milestone (`vMAJOR.MINOR.PATCH`) and retention/monetization KPIs in a dedicated studio ledger.
