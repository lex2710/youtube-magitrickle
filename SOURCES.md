# Sources and scope

- Upstream YouTube domain list: https://github.com/itdoginfo/allow-domains/blob/main/Services/youtube.lst
- Raw upstream list: https://raw.githubusercontent.com/itdoginfo/allow-domains/main/Services/youtube.lst
- MagiTrickle subscription: https://raw.githubusercontent.com/lex2710/youtube-magitrickle/main/YouTube.mtrickle

## Update schedule

GitHub Actions runs daily at 03:29 UTC and can also be started manually from the Actions tab. The workflow validates downloaded entries and commits changes only when the generated list differs.

## Limitations

- The feed contains domains, not a narrow official YouTube-only IP range list.
- Broad Google IP ranges are intentionally excluded because they also cover unrelated Google services.
- Some YouTube traffic may use changing hostnames or direct IP connections, so this list cannot guarantee coverage of every feature or network.
