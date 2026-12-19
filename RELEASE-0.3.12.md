# Markdown Logic 0.3.12

- Both plugins now declare `documentationUrl`, `supportUrl` and `termsOfServiceUrl` beside `icon` and `privacyPolicyUrl`, the five listing fields the Claude directory reads from `plugin.json`.
- The five main skills' `references/protocol-profiles.md` link the MCP skills extension specification at its live address (`/specification/beta/skills`); the old stable path returns 404.

Build with `python3 tools/validate-claude-directory-zips.py --build`, and verify by running it without `--build`.
