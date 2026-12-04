# Sources and scope

- Upstream YouTube domain list: https://github.com/itdoginfo/allow-domains/blob/main/Services/youtube.lst
- Raw upstream list: https://raw.githubusercontent.com/itdoginfo/allow-domains/main/Services/youtube.lst
- IPv4 entries: DNS A-record resolution of the domains in the upstream list, performed by the GitHub Actions runner at update time.
- MagiTrickle subscription: https://raw.githubusercontent.com/lex2710/youtube-magitrickle/main/YouTube.mtrickle

## Update schedule

GitHub Actions runs daily at 03:29 UTC and can also be started manually from the Actions tab. The workflow validates domains, resolves current IPv4 addresses, and commits changes only when the generated list differs.

## Limitations

- IPv4 entries are individual `/32` host routes derived from DNS answers; they are not official or stable YouTube network allocations.
- DNS answers vary by time, resolver, and region. A daily snapshot may miss addresses that appear between updates.
- Broad Google IP ranges are intentionally excluded because they also cover unrelated Google services.
- Some YouTube traffic may use changing hostnames or direct IP connections, so the list cannot guarantee coverage of every feature or network.
