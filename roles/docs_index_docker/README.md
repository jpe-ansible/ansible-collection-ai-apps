# docs_index_docker

Runs [Grounded Docs](https://github.com/arabold/docs-mcp-server), a searchable index of product documentation. Each
product version has its own index, so a search for one version never returns another version's page.

Agents connect to `http://<guest>:<port>/mcp`; the port is `docs_index_docker_port`. They can search and read. They cannot add or remove
documentation, and the server fetches no page for them.

## Usage

One entry in `docs_index_docker_products` adds a product or a version:

```yaml
docs_index_docker_products:
  - name: cribl-stream
    versions: ["4.19", "4.20"]
    url: https://docs.cribl.io/stream/{version}/
```

Then add `docs_index_scrape` to the tags of a run. That run starts the indexer, which works through the missing versions in the background, one
page at a time; no other run fetches a page. The indexer runs inside the tunnel of [`vpn_exit_docker`](../vpn_exit_docker/README.md) and has no other network.

This shows how far it is, run in the directory set by `docs_index_docker_data_dir`. A version is ready when its status is `completed`; a run with the
tag builds every other version again.

```bash
docker compose exec server node dist/index.js list
```

The other variables are in [`meta/argument_specs.yml`](meta/argument_specs.yml).
