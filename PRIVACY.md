# Privacy preparation

Public author: Josher. This package intentionally excludes private contact details, local user paths, credentials, real network identifiers and device serials. Existing placeholders such as [MAC], [IP] and [DEVICE-SERIAL] remain.

Version 1.1 removes image-generation metadata, PDF environment and generation timestamps, and exact local USB test timestamps. Performance measurements and log contents are unchanged. The nine PDF pages render identically to the prior version. Embedded HTML images match the cleaned PNGs. ZIP timestamps are normalized to the release date.

This package contains methods and configuration excerpts, not a complete source-code/firmware build. No new license is granted here. This audit does not clean GitHub account settings or existing Git commit history.

The initial GitHub publication copy updates README and publishing/draft links, adds .nojekyll for static hosting, and reseals the manifest. Original measurements, logs, figures and the PDF remain byte-identical to the audited v1.1 privacy package.
