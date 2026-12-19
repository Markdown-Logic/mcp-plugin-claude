# Markdown Logic Express

Markdown Logic Express gives your AI assistant Markdown Logic's formatting and conversion services: turn Markdown you supply into polished PDF, DOCX, HTML or EPUB files. No account needed.

## Connection

Endpoint: `https://markdownlogic.com/mcp`

Authentication: `none`

Its declared hosted connection accepts supplied Markdown only and does not require an account or browser sign-in.

The bundled Skills explain conversion and file handling. They grant no permissions and add no server tools. Use only the tools advertised by this anonymous connection.

## Files and limits

The anonymous service converts complete supplied Markdown to PDF, DOCX, HTML or EPUB. It cannot read private projects or fetch remote URLs. Current limits are 128 KiB of UTF-8 Markdown and 2 MiB of generated file bytes, with additional request and shared-capacity limits. Preserve the complete source. Stop on capacity refusals or uncertain results; do not silently shorten a document or retry in a loop.

File saving, attachments, Skills loading and interactive interfaces depend on the client. An embedded-file resource URI does not by itself provide a hosted or permanent download. Save or attach the actual returned bytes when supported, preserving their filename and media type. Report a refusal or unsupported file operation accurately.

Read [setup instructions and limits](help/en.md), browse [localized help](help/), and see the [localized descriptions](listing-translations.json) and [example test scenarios](review-cases.json).

## License and support

First-party configuration, Skills, documentation and the original geometric integration icon included in this package are licensed under the [MIT License](LICENSE), subject to the [license scope and notices](LICENSE-SCOPE.md). The private Markdown Logic platform remains under its existing terms. Product and third-party names, trademarks and logos are excluded from the copyright grant; third-party components retain their own licenses and notices. The license grants no right to imply endorsement.

Support: support@markdownlogic.com. [Markdown Logic](https://markdownlogic.com/) · [Privacy](https://markdownlogic.com/privacy) · [Terms](https://markdownlogic.com/terms).
