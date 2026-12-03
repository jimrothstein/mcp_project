# deepwiki-mcp.py — notes for version 2

Suggestions only. Current file left unchanged.

## Config instead of hard-coded values
- [ ] Replace hard-coded `URL`, `REPO`, `QUESTION` (lines 10-12) with `argparse` options.
      e.g. `python deepwiki-mcp.py REPO "QUESTION"` with `--url` default.
- [ ] Allow env vars (or a small `.env`) for `DEEPWIKI_URL`.

## Modes
- [ ] Real `--interactive` flag instead of commenting/uncommenting `await main()` (lines 38-39).
- [ ] Interactive loop: keep one session open, read questions from stdin one at a time.
- [ ] Accept multiple questions in one run (list from argv or file).

## Robustness
- [ ] Wrap connect/call in `try/except`; print a clear message on network or timeout failure.
- [ ] Check `result.isError` after `call_tool` and report it.
- [ ] Print only blocks that have `.text` (`getattr(block, "text", None)`), so future
      non-text content types don't crash the loop (lines 33-34).
- [ ] Add a timeout around `session.initialize()` and `call_tool`.

## Tool discovery
- [ ] Find the tool by name from `list_tools()` instead of assuming `"ask_wiki_question"`
      still exists (line 28).
- [ ] Look up the input schema and build the arguments dict from it.

## Protocol / SDK
- [ ] Add `--log-level` (default off) using `logging.basicConfig(level=...)` so SDK
      request/response debug lines from `mcp.shared.session` can be recorded to a file.
- [ ] Unpack all three values from `streamable_http_client`: `(read, write, get_session_id)`
      rather than two (line 16). Requires an SDK version that returns the 3-tuple; check
      `mcp` version first, and record the session id for logging/troubleshooting.

## Output
- [ ] Reduce JSON output. Default run should print only the answer, not every tool's
      `input_schema` (lines 22-25). Make the schema dump opt-in via `--schema` / `--verbose`.
- [ ] `--json` flag to emit raw JSON instead of printed prose.
- [ ] Send diagnostics to stderr / use `logging`; keep stdout for answers.

## Housekeeping
- [ ] Type hints and a `main(argv) -> int` signature; return exit codes.
- [ ] Pin the `mcp` dependency version in `requirements.txt` / `pyproject.toml`.
- [ ] Name the entry point consistently (e.g. move to `src/deepwiki_mcp/cli.py`).
