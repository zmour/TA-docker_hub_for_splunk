# Docker Hub: Microsoft Sentinel, Google SecOps and Elastic

The same data source as the Splunk add-on of this repository, for three other platforms.

| Platform | What is here |
|---|---|
| Microsoft Sentinel | `sentinel/Solutions/Docker Hub`: CCF connector, 1 parser(s), 2 analytic rules, 1 hunting query |
| Google SecOps | not ported: a `docker_hub` integration already exists in content-hub |
| Elastic | [`docker_hub`](https://github.com/zmour/integrations/tree/add-docker_hub-integration/packages/docker_hub) |

**Not tested on a real Docker Hub account, Sentinel workspace or SecOps instance yet.** The checks below ran offline.

## What became of the Splunk add-on

| Splunk | Microsoft Sentinel |
|---|---|
| Input and source type `dockerhub:audit` | Table `DockerHub_Audit_CL`, filled by the CCF connector |
| CIM mapping (Change) | Parsers `DockerHubAuditEvent`, with ASIM-style field names |
| Encrypted account | Secure parameters of the connector |
| Proxy, log level | Dropped: the collection runs in Azure |
| Position in the KV store | Dropped: Sentinel keeps the time window |

Detections are new, the add-on had none:

- **Mass deletion** (High): One actor deleted at least 10 repositories, tags, teams or members in one hour.
- **Image pushed by an actor not seen before** (Medium): An account pushed an image to a repository where it had not pushed in the last 14 days. A stolen token is a common way to publish a trojanized image.

## Checks

| Check | Result |
|---|---|
| Azure-Sentinel local validation (39 checks or more) | no failure; the .NET tests were skipped, no .NET here |
| KQL of the transforms, parsers, rules and hunting queries, with the Kusto language service | no error |
| ARM-TTK, run by the V3.1 packager | 50 passed, 0 failed |
| Elastic package: pipelines, CEL program against a simulated API, package-spec | all passed; `elastic-package test` not run |

The packager looks up the Microsoft catalogue, which was not reachable. A new solution has no entry there, so the lookup was answered with an empty list.

## Limits

- The activity log documented by Docker lists no image pull, only pushes and changes.
- Google SecOps: not ported, a `docker_hub` response integration already exists in content-hub.

## Send upstream

1. **Sentinel**: copy `sentinel/` over a fork of Azure/Azure-Sentinel, add `DockerHubCCF` to `.script/tests/detectionTemplateSchemaValidation/ValidConnectorIds.json`, open the pull request. `publisherId` in `SolutionMetadata.json` must be the one of your Partner Center account.

Docker Hub is a trademark of its owner. These ports are not affiliated with or endorsed by Docker Hub, Microsoft, Google or Elastic.

Author: Ali Zemour (ali.zemour@gmail.com)
