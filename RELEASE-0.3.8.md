# Claude directory correction 0.3.8

The Claude plugin directory refused 0.3.7 because its text matched install wording. The flagged files were the five copies of `skills/*/references/protocol-profiles.md` in Markdown Logic. Both package READMEs and one review scenario used the same wording.

- The five protocol-profiles references now match the corrected canonical Markdown Logic skill text: "a generic SDK request API" and "Do not submit or add a plugin, create sign-in secrets, or change permissions merely to test this workflow." Nothing else in the skills changed.
- The Connection sections of both READMEs no longer give an install step. The Markdown Logic README says an account is required, with Free and Paid plans available.
- The Markdown Logic description in `plugin.json` and all 14 `listing-translations.json` locales ends with the same account sentence.
- The review scenario says "the host" instead of "the installed host".

Servers, endpoints, OAuth, help, the public plugin's description and the other vendors' packages are unchanged. Build with `python3 tools/validate-claude-directory-zips.py --build`, and verify by running it without `--build`.
