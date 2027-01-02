# Changelog

## [0.9.2](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.9.1...v0.9.2) (2027-01-02)


### Bug Fixes

* **agent_exec:** name the light model by the router's alias ([#98](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/98)) ([772b5ec](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/772b5ec43fa81a572f8e23085c47b98c099b72dd))

## [0.9.1](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.9.0...v0.9.1) (2027-01-02)


### Bug Fixes

* **agent_exec:** reach both model tiers through the router ([#95](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/95)) ([0cf8bc0](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/0cf8bc09d8280cb347dc31b507aba76fccedd150))

## [0.9.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.9...v0.9.0) (2026-12-31)


### Features

* **dify_docker:** make no API key per catalog app ([#92](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/92)) ([1d9c892](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/1d9c8929657defd82ffcf4f32bcdc0b57597646f))

## [0.8.9](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.8...v0.8.9) (2026-12-30)


### Bug Fixes

* **langgraph:** update the chat UI base image ([#89](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/89)) ([3211741](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/3211741ce751bd4bbe39d56097be74b91cd67ac4))

## [0.8.8](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.7...v0.8.8) (2026-12-29)


### Bug Fixes

* **dify_docker:** read free space with df on every host ([#86](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/86)) ([36db5b6](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/36db5b6e17bd6c530be911313dee8cf241caa4fc))

## [0.8.7](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.6...v0.8.7) (2026-12-29)


### Bug Fixes

* **dify_docker:** end the backup wait after 875 seconds ([#81](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/81)) ([e9b73b9](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/e9b73b9d6156b75bd3ed7252830d238025ccfb4c))
* **open_webui:** restart after an upgrade and save the model after the restart ([#80](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/80)) ([49dfbaf](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/49dfbaf27a6a42fe35a799a0afe9059b85bf8893))

## [0.8.6](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.5...v0.8.6) (2026-12-29)


### Bug Fixes

* **galaxy:** ship only the files of the collection ([#77](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/77)) ([eebd621](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/eebd621faa67b76ab67627c8d575f0ea378336c7))

## [0.8.5](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.4...v0.8.5) (2026-12-29)


### Bug Fixes

* **llamaindex:** embed all documents before the collection is replaced ([#74](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/74)) ([9c1776c](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/9c1776cb855d4aa61e0f3b4cf5c158bf3f0d6d80))

## [0.8.4](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.3...v0.8.4) (2026-12-28)


### Bug Fixes

* download the Langflow and Sim images in their own step ([#70](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/70)) ([2a8bec4](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/2a8bec418ac5f515c83c4960856f3477b6fc87ec))

## [0.8.3](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.2...v0.8.3) (2026-12-28)


### Bug Fixes

* leave the database folders of Langflow and Sim alone ([#67](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/67)) ([17c52f0](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/17c52f0a18dd7feaa56888f2c5247a8757940b94))

## [0.8.2](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.1...v0.8.2) (2026-12-28)


### Bug Fixes

* **searxng_docker:** ask Yahoo instead of Brave ([#64](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/64)) ([9d4c939](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/9d4c93956572ffc57fb6fb05e9e94ac0e6f8e83f))

## [0.8.1](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.8.0...v0.8.1) (2026-12-28)


### Bug Fixes

* report a recreated container as changed ([#60](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/60)) ([64d29f7](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/64d29f70fe86e9e69bc2619654cf61a3660f9f09))

## [0.8.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.6...v0.8.0) (2026-12-28)


### Features

* add the agent_exec role ([#29](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/29)) ([98bf023](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/98bf02308a61f1820d817dca383fa65c84d925b5))

## [0.7.6](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.5...v0.7.6) (2026-12-27)


### Bug Fixes

* **searxng_docker:** switch on every listed engine ([#55](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/55)) ([bdd248a](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/bdd248ae2bf37d2e018d88bb0847410e16447d8e))

## [0.7.5](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.4...v0.7.5) (2026-12-27)


### Bug Fixes

* **searxng_docker:** run the container as the owner of its settings file ([#52](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/52)) ([61dafe4](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/61dafe4db07f746cdb90f310d189a40c1464459f))

## [0.7.4](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.3...v0.7.4) (2026-12-27)


### Bug Fixes

* **renovate:** track every version pin ([#49](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/49)) ([e483a40](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/e483a406a41bb3714d229154a090432be9ea75d2))

## [0.7.3](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.2...v0.7.3) (2026-12-27)


### Bug Fixes

* **langgraph:** report a change only when a container changes ([#46](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/46)) ([f4a8cd8](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/f4a8cd823aa96bb0b2c6cf92562b04c5fdb66bc4))

## [0.7.2](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.1...v0.7.2) (2026-12-27)


### Bug Fixes

* **langgraph:** fetch the prompt catalog over git ([#43](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/43)) ([e4ad4a2](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/e4ad4a218593f800ea4ccb74079b3651a3bce7ac))

## [0.7.1](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.7.0...v0.7.1) (2026-12-27)


### Bug Fixes

* **langgraph:** build the prompt catalog in check mode ([#40](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/40)) ([2409e31](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/2409e31efb970edeba5178bc6d9cf5594259e552))

## [0.7.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.6.0...v0.7.0) (2026-12-27)


### Features

* add the freellmapi_docker role ([#28](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/28)) ([cf96ae2](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/cf96ae260fbc413443441966b0baf0caad3215f9))
* add the next_ai_drawio_docker role ([#27](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/27)) ([8521b47](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/8521b47aba1e6d09218d12800298202bc42f2d5e))

## [0.6.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.5.0...v0.6.0) (2026-12-27)


### Features

* **docling_serve:** add the Docling Serve role ([#30](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/30)) ([18da61e](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/18da61ecec71bff428410846fdfe51e48bda36ab))
* **llamaindex:** add the LlamaIndex role ([#31](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/31)) ([fe74a55](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/fe74a55fc9971a5b077e215aaf3461f0eeca1770))
* **sim_docker:** add the Sim role ([#24](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/24)) ([4f3e03e](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/4f3e03e7525229aa4d5d877c586e9a2e7c872bcf))
* **vpn_exit_docker:** require HTTP proxy authentication ([#32](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/32)) ([0ea28b6](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/0ea28b6081bce5769d448c2dbff019df670e118a))


### Bug Fixes

* **tests:** give the two role contract tests different file names ([#33](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/33)) ([f5a7a1d](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/f5a7a1dc7931aee510974f12473ef295ffa8543c))

## [0.5.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.4.1...v0.5.0) (2026-12-26)


### Features

* **ai-apps:** add reusable Open WebUI role ([e1827a1](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/e1827a1bd81329dd4a1cf4a7cef81622059a53ef))
* **open_webui:** add the Open WebUI role ([#22](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/22)) ([e1827a1](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/e1827a1bd81329dd4a1cf4a7cef81622059a53ef))

## [0.4.1](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.4.0...v0.4.1) (2026-12-26)


### Bug Fixes

* **docs_index_docker:** read one page at a time ([#18](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/18)) ([0e47358](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/0e47358a13932520132053042444d2168d670e2f))

## [0.4.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.3.0...v0.4.0) (2026-12-26)


### Features

* **searxng_docker:** serve web search results as JSON ([#14](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/14)) ([38fb0c2](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/38fb0c24fef2b21552106ec769252279196ffeed))

## [0.3.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.2.0...v0.3.0) (2026-12-25)


### Features

* **docs_index_docker:** serve product documentation by exact version ([#11](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/11)) ([a6e2b67](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/a6e2b67e6bea08f967343ee9ec82ed9a26e3b872))

## [0.2.0](https://github.com/jpe-ansible/ansible-collection-ai-apps/compare/v0.1.0...v0.2.0) (2026-12-24)


### Features

* describe the arguments of crawl4ai_docker and langgraph_docker ([#8](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/8)) ([4e53155](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/4e531554e01a8b297313198cf07c9bcb323bae85))

## 0.1.0 (2026-12-24)


### Features

* **crawl4ai_docker:** take over the role from ansible-proxmox-ai ([#4](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/4)) ([03371de](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/03371deadaa300e8013cd6a84fdd384a0ad82578))
* **dify_docker:** take over the role from ansible-proxmox-ai ([#2](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/2)) ([5d417bf](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/5d417bfd9cb3de8bcb6d0f67ae3adc5c831fa101))
* **langgraph_docker:** set up the collection with its first role ([#1](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues/1)) ([dc39b6f](https://github.com/jpe-ansible/ansible-collection-ai-apps/commit/dc39b6f8182ffd8f999eb47b60efdad0b7f76bd9))

## Changelog
