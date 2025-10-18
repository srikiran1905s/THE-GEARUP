### Repo: THE-GEARUP (WrenchAI) — Copilot instructions for automated code edits

This file gives concise, actionable guidance for AI assistants working on this Streamlit-based WrenchAI project. Focus on small, deterministic changes; prefer preserving UX and existing data shapes.

High-level intent
- Purpose: interactive Streamlit app for mechanics (diagnostics, OBD-II simulation, AI chat, forum). Main entry: `app.py` (Streamlit). Supporting launcher: `start_app.py`, `run_app.py`, and Windows scripts `run_wrenchai*.bat/.ps1`.
- Architecture: single-process Streamlit app with modular components in `components/`. Key components:
  - `components/chat_interface.py` — chat UI and simple rule-based responses.
  - `components/obd_tools.py` — OBD code DB, scanner simulation, live monitor mock.
  - `components/sidebar.py` — quick actions and navigation hooks used by `app.py`.
  - `components/vehicle_database.py` — manufacturer & model grid (loaded inline in `app.py`).

What to change and how
- Small UI changes: prefer editing component files that render the UI (e.g. `components/chat_interface.py`, `components/obd_tools.py`, `app.py`) rather than hacking large global files.
- State: uses `st.session_state` liberally. When adding features, read/write session keys consistently (e.g. `chat_history`, `obd_connected`, `authenticated`, `selected_vehicle`). Keep existing keys unchanged unless migrating.
- Data shapes: OBD codes and VEHICLE_DATABASE are plain dicts. New functionality that consumes them should accept the same dict shapes (keys: code -> {description, category, severity, common_causes, solutions}).

Run / test / debug
- Primary dev command (local):

  ```powershell
  streamlit run app.py
  ```

- Alternative quick launcher (works around some Unicode issues):

  ```powershell
  python start_app.py
  ```

- If dependencies missing:

  ```powershell
  python install_deps.py
  pip install -r requirements.txt
  ```

- Stop the app with Ctrl+C in the terminal. Streamlit serves on port 8501 by default. Use `--server.port` to change.

Project-specific patterns and conventions
- Minimal external services: AI/ML is currently rule-based (see `generate_bot_response` in `components/chat_interface.py`). There are no external LLM API calls to update — avoid adding secrets or network calls without explicit design.
- Mock hardware integration: OBD-II flows are simulated in `components/obd_tools.py` (random samples). Real hardware integration would centralize connection state into `st.session_state['obd_connected']` and provide an adapter function (not present yet).
- UI markup: components sometimes embed raw HTML/CSS via `st.markdown(..., unsafe_allow_html=True)` and rely on `styles.css`. Prefer small, safe HTML injections and leave styling in `styles.css`.
- Session-driven navigation: `app.py` toggles screens by setting session keys like `action`, `show_discussion`, `selected_vehicle`. Replicate this pattern when adding views.

Files to inspect for change examples
- `app.py` — main wiring, page config, and VEHICLE_DATABASE definition.
- `components/chat_interface.py` — example: how chat messages are appended to `st.session_state.chat_history` and how `generate_bot_response` is implemented.
- `components/obd_tools.py` — shows simulated scanning, code DB structure, and functions like `get_code_info(code)` used for lookup.
- `components/sidebar.py` — buttons set `st.session_state.action` values; match these string values when handling actions.

Testing guidance
- Smoke test: run Streamlit and exercise the main flows: login (demo), Vehicle Database, OBD tools (connect -> quick scan -> view codes), Chat (send known code queries like `P0171`), Discussion (create a post). Verify `st.session_state` keys updated.
- Unit tests: repository has `test_app.py` and `test_python.py`. Run tests with pytest if present.

Edge-cases and gotchas
- Unicode: historic issues noted — use `start_app.py` or the batch launcher on Windows if you see encoding errors.
- Session persistence: session-only — data is ephemeral. Do not assume persistent DB when adding features.
- Avoid adding heavy, synchronous network calls to the Streamlit main thread; use background tasks or async adapters if needed.

When merging or refactoring
- Preserve public function names referenced across components: `render_chat_widget`, `render_obd_tools`, `render_sidebar`, `render_vehicle_database`.
- If you move hard-coded data (e.g., VEHICLE_DATABASE or OBD_CODES) to separate modules, update imports in `app.py` and tests.

Examples (copy-paste patterns)
- Append chat message:

  ```python
  st.session_state.chat_history.append({"role": "user", "message": user_input, "timestamp": datetime.now()})
  ```

- Set an action from sidebar:

  ```python
  st.session_state.action = "scan"
  ```

Contribute safely
- Keep edits small and runnable. Run Streamlit after changes and verify there are no new uncaught exceptions. Fix lint/type errors if introduced.
- Don't add secrets or external API keys directly in the repo. If needed, use `python-dotenv` and `os.environ` (the repo already includes `python-dotenv` in `requirements.txt`).

If you need clarification
- Ask which user story to prioritize (UI, OBD integration, or chat intelligence). Point to specific files listed above and include a short PR summary describing session keys added/modified.

---
If this file needs edits or additions, leave short, targeted notes in a follow-up PR rather than broad rewrites.
