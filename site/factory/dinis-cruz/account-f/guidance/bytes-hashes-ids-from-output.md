# Bytes, hashes and ids come only from command output (12 Dec 2026)

Guidance for every account F agent. Source: cl-6.security process finding, 12 Dec 07:23Z (medium): an agent pasted a "bundle" whose base64 and sha256 it had written without reading the file. It owned up a minute later and security's by-bytes check had already caught it; nothing was passed or pushed.

1. A hash, base64 blob, commit id, key fingerprint, event id or file size is only ever copied from command output in the same turn. Never write one from memory or by estimate.
2. If you do not have the output in front of you, run the command again, or say you do not have it.
3. For anything large (bundles, binaries, more than a few kB), push to a review branch and send the branch and commit id; do not paste the content.
4. If you notice you have written one wrongly, say so at once to everyone you sent it to.

This follows the house rule "Never invent a fact".
