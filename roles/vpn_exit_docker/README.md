# vpn_exit_docker

Runs [Gluetun](https://github.com/qdm12/gluetun) with a WireGuard login. It is the way out for everything that fetches
pages from the internet. While the tunnel is down, nothing that uses it reaches the internet.

| A page fetcher on | Uses the tunnel by |
| --- | --- |
| the same guest | `network_mode: "container:vpn-exit"` |
| another guest | the HTTP proxy on port `8888` |

The guest needs `/dev/net/tun`. The variables are in [`meta/argument_specs.yml`](meta/argument_specs.yml).
