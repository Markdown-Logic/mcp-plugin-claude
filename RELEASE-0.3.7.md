# Claude directory correction 0.3.7

The canonical 0.3.6 ZIPs had their root plugin manifests and MCP dotfiles intact, but both bundled the same generic device/client help. Main declared the authenticated service while help instructed users to add the anonymous service, and Public declared the anonymous service while help instructed users to add the authenticated service. The original submission portal upload was not independently available for comparison.

Each 0.3.7 archive now explicitly declares only its intended fixed HTTPS MCP endpoint inline in the root plugin manifest, with matching root MCP config. Main uses Markdown Logic browser OAuth. Public uses anonymous Markdown conversion and contains no private connection instructions. All existing help locales remain, with only the edition-appropriate guidance. The underlying servers, OAuth policy, skills and other vendors' packages are unchanged.

Reproduce using `python3 tools/validate-claude-directory-zips.py --build`, verify using the same command without `--build`, and test extracted package roots with `claude plugin validate --profile directory --strict`. Local validation is not directory review or publication. These candidate archives have not been submitted.
