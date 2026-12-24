# docs_index_docker

Runs [Grounded Docs](https://github.com/arabold/docs-mcp-server), a searchable index of product documentation. Each
product version has its own index, so a search for one version never returns another version's page.

Agents connect to `http://<guest>:6280/mcp`. They can search and read. They cannot add or remove documentation, and the server fetches no page for them.

## Add a product or a version

One entry in `docs_index_docker_products`:

```yaml
docs_index_docker_products:
  - name: cribl-stream
    versions: ["4.19", "4.20"]
    url: https://docs.cribl.io/stream/{version}/
```

Then add `docs_index_scrape` to the tags of a run. That run indexes what is missing; no other run fetches a page. The indexer runs inside the tunnel
of [`vpn_exit_docker`](../vpn_exit_docker/README.md) and has no other network.

The other variables are in [`meta/argument_specs.yml`](meta/argument_specs.yml).
