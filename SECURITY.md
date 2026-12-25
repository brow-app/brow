# Security

## Reporting a problem

Please don't write the details of a security problem in a public issue. Instead,
[open an issue](https://github.com/brow-app/brow/issues/new) that only says you
found one, or write to [@brow_app](https://x.com/brow_app) on X, and we'll find a
private way to talk.

Then tell us what happens, how to make it happen, and which version of brow you use
(Settings › About). brow is a personal project, so there is no bounty and no
promised answer time.

If the problem is also in Helium or Chromium, please report it there too:
[Helium](https://github.com/imputnet/helium),
[Chromium](https://www.chromium.org/Home/chromium-security/reporting-security-bugs/).

## Which version gets fixes

Only the newest one. brow doesn't update itself and doesn't tell you about new
versions, so please look at [Releases](https://github.com/brow-app/brow/releases)
from time to time. Security fixes for Chromium reach brow with a new brow release.

## What to know

- brow isn't signed with a paid Apple developer ID and isn't notarized by Apple.
- Like Helium, brow is built without Google Safe Browsing, so it doesn't warn you
  about known phishing or malware websites.
- Other programs you run on your Mac can reach into brow. Only install programs
  you trust.

## Checking your download

Each release lists the SHA-256 checksum of its .dmg. Compare it with yours:

    shasum -a 256 ~/Downloads/brow-<version>.dmg
