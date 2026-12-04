# YouTube routing rules for MagiTrickle

This repository contains only the YouTube domain subscription.

## MagiTrickle subscription URL

`https://raw.githubusercontent.com/lex2710/youtube-magitrickle/main/YouTube.mtrickle`

Add this URL as a subscription in MagiTrickle, associate it with your YouTube routing group, and set the refresh interval to 86400 seconds (24 hours).

## Automatic updates

GitHub Actions downloads the community-maintained YouTube domain list daily at 03:29 UTC, validates the entries, and commits the updated `YouTube.mtrickle` file only when it changes.

You can also run the workflow manually from the **Actions** tab.

## Scope and limitations

This is a domain-only list. It does not include broad Google IP ranges because those ranges also serve unrelated Google products and could route more traffic through the VPN than intended. Domain-based routing may not catch direct-IP connections, and no community list can guarantee coverage of every YouTube endpoint or network.
