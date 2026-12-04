# YouTube routing rules for MagiTrickle

This repository contains the YouTube domain list plus best-effort IPv4 host routes derived from current DNS A records.

## MagiTrickle subscription URL

`https://raw.githubusercontent.com/lex2710/youtube-magitrickle/main/YouTube.mtrickle`

Add this URL as a subscription in MagiTrickle, associate it with your YouTube routing group, and set the refresh interval to 86400 seconds (24 hours).

## Automatic updates

GitHub Actions downloads the community-maintained YouTube domain list daily at 03:29 UTC, resolves its domains to current IPv4 A records, validates the results, and commits the updated `YouTube.mtrickle` file only when it changes.

You can also run the workflow manually from the **Actions** tab.

## IPv4 behavior and limitations

- IPv4 addresses are generated as `/32` host routes from DNS A records for the domains in the upstream YouTube list.
- This is a snapshot of DNS answers at workflow time, not a stable or official YouTube IPv4 allocation list. Addresses can change between daily updates.
- DNS resolution may return different addresses depending on the resolver and region; some hostnames may not resolve during a run.
- Broad Google IP ranges are intentionally excluded because they also serve unrelated Google products and would route unrelated traffic through the VPN.
- Domains and DNS-derived IPv4 routes are best-effort; this cannot guarantee coverage of every YouTube endpoint or network.
