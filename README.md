# Jarvis

JARVIS is a modular personal assistant built around voice interaction, memory layers, model routing, agent orchestration, MCP tool execution, and device-aware automation. The current repository reflects the consolidated state of the system after phases 1 through 20 were reorganized into a cleaner layout under `core/`, `memory_stack/`, `execution_threads/`, and the top-level runtime entrypoints.

This README is intentionally broad: it documents the main runtime, the phase timeline, the implemented memory architecture, the active command families, the agent and MCP systems, and the setup path for macOS and Windows.

## What This Repo Contains

- Voice-first assistant runtime in `jarvis.py`.
- Memory systems for daily, tactical, lifelong, behavioral, social, and multimodal state.
- Agent orchestration for research, code, memory synthesis, and planning.
- MCP client integration for filesystem, GitHub, Notion, Slack, SQLite, memory, and browser automation.
- Platform integrations for GitHub, Home Assistant, global hotkeys, camera, screen parsing, TTS, and model routing.
- Training and research scripts under `training/`.

## Quick Start

### macOS

```bash
cd /Users/tayyab/Projects/jarvis
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python jarvis.py
```

Recommended system packages on macOS:

```bash
brew install portaudio ffmpeg tesseract cmake
xcode-select --install
```

### Windows

```powershell
cd C:\path\to\jarvis
py -3.11 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python jarvis.py
```

Recommended Windows prerequisites:

- Python 3.11 or newer.
- Git.
- Microsoft Visual C++ Build Tools.
- Tesseract OCR if you want screen OCR fallback.

Windows support is strongest for the Python-only subsystems. Several OS integrations in the current codebase are macOS-specific because they depend on AppleScript, `afplay`, Calendar, and other macOS APIs.

## Environment Variables

Create a `.env` file in the repo root for optional integrations.

| Variable | Purpose |
|---|---|
| `GROQ_API_KEY` | Groq LLM access used by the main runtime. |
| `ANTHROPIC_API_KEY` | Cloud fallback in model routing. |
| `GITHUB_TOKEN` | GitHub issue creation and push helpers. |
| `NOTION_API_KEY` | Notion MCP server access. |
| `SLACK_BOT_TOKEN` | Slack MCP server access. |
| `SLACK_TEAM_ID` | Slack workspace ID for the MCP server. |
| `BRAVE_API_KEY` | Brave Search MCP server access. |
| `HA_BASE_URL` | Home Assistant URL, default `http://homeassistant.local:8123`. |
| `HA_TOKEN` | Home Assistant bearer token. |
| `JARVIS_TTS_BACKEND` | `edge` or `google`. |
| `JARVIS_PEERS` | Comma-separated peer hosts for multi-device sync. |
| `JARVIS_MODE` | UI mode switch, for example `compact` or `fullscreen`. |

## Repository Layout

```text
jarvis/
├── jarvis.py                  # Main runtime and intent handler
├── jarvis_agents.py           # Legacy/top-level agent orchestration wrapper
├── jarvis_mcp.py              # Legacy/top-level MCP orchestration wrapper
├── core/
│   ├── agents/                # Agent graph, MoA, autonomy, HTN, research
│   ├── execution/             # Persistent executor and TTS
│   ├── mcp/                   # MCP client and server bootstrap logic
│   ├── memory/               # Memory stack and specialized memory systems
│   ├── orchestration/         # Model routing, budgets, world model, HSL sync
│   ├── platforms/             # GitHub, Home Assistant, hotkeys
│   └── sensing/               # Face, language, emotion, OmniParser client
├── config/                   # Startup preferences and MCP server config
├── execution_threads/        # Persistent execution thread state
├── memory_stack/             # Goal, CMS, HSL sync, and world state storage
├── multimodal_memory/        # Screenshots, documents, chroma store
├── research_output/          # Overnight research digests
├── training/                 # LoRA, reasoning distillation, and voice training
└── OmniParser/               # Optional external checkout for screen parsing
```

## Phase Timeline

The repository preserves phase markers in code comments and docs, but the earlier phases were later consolidated. The timeline below reflects the actual functional milestones in the current checkout.

### Phase 1-11: Foundation

The early phases established the assistant’s basic runtime: voice capture, transcription, text-to-speech, app control, search, file and web workflows, camera and screen handling, and the first memory plumbing. Those capabilities now live in the unified runtime and the core packages.

Main surfaces from this foundation:

- Voice input and wake-word handling.
- TTS playback with interruption control.
- App launch/close, URL opening, search, screenshots, lock screen, and media control.
- File reading, PDF/document summarization, code execution, and debugging.
- Camera, face recognition, screen reading, and OCR/semantic parsing.
- Basic memory persistence and prompt context building.

### Phase 12: AGI Architecture and HUD

Phase 12 introduced the larger JARVIS runtime framing:

- The Iron Man style HUD.
- HSL live state display.
- An orchestrated main loop rather than isolated commands.
- The current startup banner still identifies the system as Phase 12 in `jarvis.py`.

### Phase 16: Memory, Proactivity, and Productivity

Phase 16 expands the assistant around ongoing work and personal context:

- Task chains for deferred reminders tied to follow-up actions.
- Email/Gmail reading.
- Social memory.
- Routine learning and habit summary behavior.
- Stronger model routing for task-specific behavior.
- Memory statistics and memory compression workflows.
- Behavioral dashboard and L1/L3 summary commands.

### Phase 17: Goals, Planning, World Model, Home Control

Phase 17 adds more durable planning and environmental awareness:

- Goal engine and goal summaries.
- Autonomy planner for stepwise plans.
- World model for apps, projects, files, and network context.
- Home Assistant integration for lights, temperature, and device state.
- HSL orchestration across devices.

### Phase 18: Model Coordination and Status Reporting

Phase 18 focuses on orchestration and transparency:

- Mixture of Agents routing.
- Titan memory for surprise-based retention.
- Agent graph status and sub-agent coordination.
- Compute budget tracking.
- Benchmarks and evaluation commands.
- Filter/reliability status surfaces.

### Phase 19: Goals, HTN, Peer Sync, and Reporting

Phase 19 deepens the planning and multi-device stack:

- Explicit goal add/view/complete flows.
- HTN decomposition.
- Decision and reasoning trace reporting.
- Device sync and peer status.
- Planner status, daily review, permission status, and verification statistics.

### Phase 20: Sleeping Agents, Skills, Causal Reasoning, Multimodal Memory, Alignment

Phase 20 is the most ambitious layer and adds:

- Persistent execution threads that survive session boundaries.
- Skill learning and reuse.
- Causal reasoning over interventions and counterfactuals.
- Multimodal memory for screenshots, documents, text, and audio.
- Alignment checkpointing and behavioral audits.

Important implementation note: this checkout includes the Phase 20 command handlers and persistent executor/multimodal memory modules, but several of the original specialized Phase 20 modules are not present as standalone files anymore. In the current tree, those commands are either stubbed, commented out, or return an unavailable message where the backing module was consolidated away.

## Feature Map

### Voice and Speech

- Wake word handling.
- Stop/quiet interruption.
- TTS playback with sentence chunking.
- Voice persona switching.
- Prosody mode selection.
- Edge or Google TTS backend selection.
- Urdu and English language support.
- Dictation mode.

### App, System, and Media Control

- Open and close applications.
- Open URLs.
- Maps directions.
- Spotify play/pause/next and track info.
- System volume and screenshots.
- Lock screen.
- Bluetooth, Do Not Disturb, backlight, FaceTime, phone calls, recent docs, calculator, unit/currency conversion, podcasts, audiobooks, news, sports, and stocks.

### Web, Research, and Documents

- Search web.
- Deep research.
- Research-agent mode.
- PDF and document summarization.
- File reading and file listing.
- Browser automation through MCP.

### Productivity

- Reminders.
- Notes.
- Calendar creation and listing.
- Gmail read/send.
- iMessage sending.
- WhatsApp send/read.

### Camera, Screen, and Identity

- Camera description.
- Object detection.
- Face enrollment from image or camera.
- Face greeting.
- Screen context parsing.
- OmniParser-backed semantic screen understanding when available, OCR + LLM fallback otherwise.

### Memory, Planning, and Self-Model

- Memory stats.
- Behavioral dashboard.
- Compression and digest workflows.
- Yesterday digest.
- L3 facts.
- Social summaries.
- Routine summaries.
- Goal summaries.
- Plan creation and planner status.
- Daily review.
- Model usage stats.
- World model lookup.

### Agents and Orchestration

- Agent status.
- Mixture of Agents stats.
- Compute budget stats.
- Agent graph orchestration.
- Multi-agent research, code, calendar, and summary workers.
- HTN decomposition.
- Persistent execution threads.

### Skills and Phase 20 Commands

- Run a skill.
- List skills.
- Create a skill.
- Ask a causal question.
- Check execution thread status.
- Run an alignment checkpoint.
- Retrieve multimodal memories.

## Command Reference

This is the highest-signal command surface in the current `jarvis.py` intent map.

| Command family | Example phrases | Backing subsystem |
|---|---|---|
| Open app | open chrome, launch maps | App control |
| Open URL | open github.com | Browser automation |
| Search web | search for AI news | Web search |
| Research | research quantum computing deeply | Research agent / MoA |
| File read/list | read a file, list files | File tools / MCP |
| Summarize doc | summarize this PDF | PDF/document pipeline |
| System status | system status, wifi status | System diagnostics |
| Email | check my email, send email | Gmail integration |
| Calendar | what's on my calendar | Calendar integration |
| Reminders/notes | remind me, create a note | Productivity tools |
| Camera | what do you see, identify this | Vision / face / object detection |
| Screen | what's on my screen | Screen parsing / OmniParser |
| Code | fix the code, run code | Code tools / model routing |
| Memory | memory stats, what do you know about me | Memory stack |
| Planning | plan this, break this down | Autonomy planner / HTN |
| Goals | my goal is..., goal summary | Goal engine / goal stack |
| Home | turn on the light, set temperature | Home Assistant |
| GitHub | create github issue, push to github | GitHub helper |
| Multi-device | device status, peer devices | HSL sync |
| Phase 20 skills | list skills, create skill | Skill layer |
| Phase 20 causal | why did this happen | Causal layer |
| Phase 20 alignment | run alignment check | Alignment checkpoint |
| Phase 20 multimodal | find that screenshot | Multimodal memory |

## Memory Architecture

JARVIS uses several memory systems that serve different time horizons and retrieval styles.

### 1. MemoryStack: L0-L4 Personal Memory

Implemented in `core/memory/memory_stack.py` and exported from `core.memory`.

| Layer | Meaning | Implementation |
|---|---|---|
| L0 | Raw session buffer | Ephemeral in-memory interaction buffer |
| L1 | Daily digest | 3-line nightly summary stored in ChromaDB |
| L2 | Tactical arc | Weekly/monthly synthesis of L1 digests |
| L3 | Stable facts | Lifelong user facts promoted from repeated observation |
| L4 | Behavioral meta | Read-only communication and decision style profile |

L4 is especially important because it drives response calibration, not just recall.

### 2. ContinuumMemorySystem: Fast, Medium, Slow

Implemented in `core/memory/continuum_memory.py`.

| Tier | Meaning | Behavior |
|---|---|---|
| Fast | Immediate session context | Rolling buffer of recent turns |
| Medium | Hourly consolidation | Pattern summaries from the fast tier |
| Slow | Core personality | Stable preferences and identity traits |

This layer models memory as a spectrum instead of a binary short-term / long-term split.

### 3. TitanMemoryModule: Surprise-Based Retention

Implemented in `core/memory/titan_memory.py`.

- Stores memories when they are surprising enough to matter.
- Uses semantic distance as a practical proxy for surprise.
- Retrieves high-surprise memories first when context is ambiguous.
- Keeps a small semantic history so surprise thresholds adapt over time.

### 4. MultimodalMemory: Screens, Docs, Text, Audio

Implemented in `core/memory/multimodal_memory.py`.

- Stores screenshots, documents, and plain text interactions in a shared Chroma collection.
- Uses text as the semantic anchor for every modality.
- Returns related screenshots when the query is text-only.
- Stores raw files beside embeddings for later retrieval.

### 5. SocialMemory: Relationship Graph

Implemented in `core/memory/social_memory.py`.

- Tracks people mentioned by the user.
- Counts mentions.
- Infers simple sentiment over time.
- Keeps a short context history for each person.

### 6. GoalStack and GoalEngine

Implemented in `core/memory/goal_stack.py` and `core/orchestration/goal_engine.py`.

- `GoalStack` persists active goals, progress, deadlines, and notes.
- `GoalEngine` infers simple goals from the user’s wording.
- Both feed prompt context and summary commands.

### 7. CrossModalFusion

Implemented in `core/memory/cross_modal_fusion.py`.

- Fuses screen, voice emotion, calendar, and system state into one prompt injection string.
- Tracks freshness so stale signals are ignored.
- Provides a single cross-modal summary for the main runtime.

### Memory Storage Paths

| Path | Purpose |
|---|---|
| `memory_stack/` | CMS, goals, world model, HSL sync, and shared JSON state. |
| `memory_stack/cms/` | Continuum memory persistence. |
| `memory_stack/titan/` | Titan surprise memory Chroma store. |
| `memory_stack/hsl_sync/` | Multi-device HSL state snapshots. |
| `memory_stack/*.json` | Goals, routines, world model, social graph, HTN state. |
| `execution_threads/` | Persistent execution thread JSON files. |
| `multimodal_memory/chroma/` | Multimodal embeddings. |
| `multimodal_memory/screenshots/` | Raw screenshots. |
| `multimodal_memory/documents/` | Extracted documents. |

## Agents

### Core Agent Package

Implemented in `core/agents/` and exported by `core.agents`.

| Module | Responsibility |
|---|---|
| `agent_graph.py` | Message-passing agent graph with task-specific agents. |
| `agent_sync.py` | Cross-device sync server for HSL and L3 state. |
| `mixture_of_agents.py` | Parallel proposer plus aggregator model strategy. |
| `autonomy_planner.py` | Converts requests into step-by-step plans. |
| `htn_planner.py` | Hierarchical Task Network decomposition. |
| `research_agent.py` | Background research pipeline with follow-up synthesis. |

### Top-Level Wrappers

- `jarvis_agents.py` keeps the legacy multi-agent orchestration entrypoint.
- `jarvis_mcp.py` keeps the legacy MCP orchestration entrypoint.

### MoA Strategy

The MoA implementation uses three proposers:

- Personality.
- Reasoning.
- Domain / code.

Their outputs are synthesized into one final answer when the task is complex enough to justify the extra compute.

## MCP

### MCP Client

Implemented in `core/mcp/mcp_client.py`.

- Loads server configuration from `config/mcp_servers.json`.
- Launches servers over stdio transport.
- Injects HSL context into every tool call.
- Supports `tools/list` and `tools/call`.

### MCP Servers Configured in This Repo

| Server | Purpose |
|---|---|
| `filesystem` | Read/write local files and directories. |
| `github` | GitHub repos, issues, PRs, search. |
| `notion` | Notion pages, databases, blocks. |
| `slack` | Slack channels, messages, DMs. |
| `brave_search` | Real-time search. |
| `sqlite` | SQLite database operations. |
| `memory` | Persistent key-value memory. |
| `puppeteer` | Browser automation. |

### MCP Setup Script

The repo also includes `mcp_servers/setup_mcp.sh` for local bootstrap scenarios.

## Platforms and Integrations

| Module | Purpose |
|---|---|
| `core/platforms/github_engine.py` | Create GitHub issues and push repos. |
| `core/platforms/home_assistant.py` | Home Assistant device control. |
| `core/platforms/hotkey_engine.py` | Global keyboard shortcuts. |
| `core/sensing/face_engine.py` | Face enrollment and greeting. |
| `core/sensing/language_engine.py` | English and Urdu language routing. |
| `core/sensing/emotion_engine.py` | Text and voice emotion fusion. |
| `core/sensing/omniparser_client.py` | Screen semantic parsing with OmniParser fallback. |
| `core/execution/persistent_executor.py` | Sleeping agent execution threads. |
| `core/execution/tts_engine.py` | Sentence-by-sentence TTS playback. |
| `core/orchestration/model_router.py` | Local / cloud / code model routing. |
| `core/orchestration/compute_budget.py` | Compute tier prediction. |
| `core/orchestration/world_model.py` | Digital environment model. |
| `core/orchestration/hsl_orchestrator.py` | Multi-device HSL synchronization. |

## Installation Notes by Feature

### Core Python Packages

The repository requirements already cover the main runtime, but the active code imports a few additional packages that may need to be installed depending on your platform and which features you use.

Common packages from `requirements.txt`:

- `openai-whisper`
- `groq`
- `edge-tts`
- `google-cloud-texttospeech`
- `pyaudio`
- `python-dotenv`
- `chromadb`
- `fastapi`
- `uvicorn`
- `websockets`
- `httpx`
- `beautifulsoup4`
- `requests`
- `anthropic`
- `watchdog`
- `google-api-python-client`
- `google-auth-oauthlib`
- `opencv-python`
- `mediapipe`
- `mss`
- `imagehash`
- `Pillow`
- `psutil`
- `schedule`
- `PyPDF2`
- `python-docx`
- `pyautogui`
- `librosa`
- `numpy`
- `mcp`

Optional but useful extras used by some code paths:

- `face_recognition`
- `pynput`
- `pytesseract`
- `ddgs`

### macOS System Dependencies

- `portaudio` for `pyaudio`.
- `ffmpeg` for audio handling and conversion.
- `tesseract` for OCR fallback.
- `cmake` and Xcode command line tools if a package needs compilation.

### Windows System Dependencies

- Microsoft Visual C++ Build Tools.
- A supported Python 3.11+ installation.
- Tesseract OCR if you want the OCR fallback for screen parsing.

### Features That Are macOS-Only in the Current Codebase

- AppleScript-driven app and Calendar control.
- `afplay`-based TTS playback.
- macOS lock screen, Bluetooth, FaceTime, Do Not Disturb, and keyboard backlight controls.
- Some world-model and network discovery steps that call macOS system utilities.

## Current Implementation Caveats

This repository is a working assistant codebase, but it is not a perfect one-to-one mapping of every historical phase module.

- Some phase 20 concepts are represented as command handlers even though the original standalone modules were removed during consolidation.
- `SkillLibrary`, `CausalEngine`, `AlignmentChecker`, and several safety/verification modules are referenced in the runtime comments or command handlers, but they are not present as standalone files in the current tree.
- `OmniParser/` exists as a separate external checkout in the workspace; it is optional and not part of the main repo history.

## Useful Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Start the assistant
python jarvis.py

# Run a phase-specific test file
python -m pytest test_phase18_features.py

# Inspect the workspace layout
find . -maxdepth 2 -type f | head
```

## Suggested Validation

If you change runtime behavior, these are the most relevant smoke checks:

- Start `python jarvis.py` and confirm startup logs show the core systems coming online.
- Check memory commands such as `memory stats`, `what do you know about me`, and `behavioral dashboard`.
- Verify file, screen, and camera commands on the target platform.
- Confirm MCP servers start when their tokens are configured.
- Verify `push to github` and GitHub issue creation if `GITHUB_TOKEN` is present.

## Where To Extend The System

- Add new voice or UI commands in `jarvis.py`.
- Add new memory behavior under `core/memory/`.
- Add new routing logic in `core/orchestration/`.
- Add new specialized agents in `core/agents/`.
- Add new external tools through `core/mcp/` and `config/mcp_servers.json`.
- Add new platform integrations under `core/platforms/`.

## Summary

JARVIS is currently organized as a consolidated assistant platform with a broad command surface, layered memory, agent orchestration, MCP integration, and a strong bias toward local execution with selective cloud fallback.

If you want, the next useful follow-up is to split this README into `README.md` plus a set of shorter docs like `docs/phases.md`, `docs/memory.md`, and `docs/integrations.md` so the root README stays readable while the details remain preserved.
