# kyro-media

Kyro's autonomous content engine: research → scripts → rendered videos → Buffer drafts → schedule → metrics → weekly strategy.

**Scheduled runs: follow RUNBOOK.md step by step.** It holds the hard rules (drafts only, verified facts only, no invented numbers), the Buffer ids and the script format.

Layout:
- `engine/`: render.py (script → MP4), draw.py (characters, scenes, overlays), audio.py (voices, sfx, music), qa.py (quality gate), engine.py (brief, queue planner, metrics, weekly), publish.py (public relay for Buffer), build_dashboard.py, catalog/ (characters, formats), scripts/ (every video's script)
- `state/`: the engine's memory (library, metrics history, strategy, facts with sources, settings, runs, reports)
- `dashboard/`: the control-center page (published as a Claude artifact; settings and requests live in its database)

Tests: `cd engine && python3 test_engine.py`
