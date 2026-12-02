# OpenDesign: check Docker before starting the app

**Open-source documentation · Draft PR submitted upstream**

OpenDesign’s Docker quickstart asks readers to confirm that Compose is installed, then takes them through app configuration before starting Docker containers. A user can pass the first check while the Docker Engine is stopped. Moving the connection check up lets readers resolve the problem before editing configuration.

The gap came from [OpenDesign issue #2801](https://github.com/nexu-io/open-design/issues/2801). The issue was closed by [PR #2807](https://github.com/nexu-io/open-design/pull/2807), which fixed a different problem: finding the source-install daemon URL. The Docker preflight is still missing from [the revision reviewed for this sample](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/QUICKSTART.md#L33-L43).

## Before

Excerpt from the original `QUICKSTART.md`:

> * Docker Desktop
> * Docker Compose v2
>
> Verify Docker is installed correctly:

```bash
docker compose version
```

The command confirms the installed Compose version. It doesn't tell the reader whether the Docker CLI can reach the engine that will run the containers.

## After

### Requirements

* Docker Desktop, installed and running
* Docker Compose v2

Before you continue, check that Compose is installed and that the Docker CLI can reach the Docker Engine:

```bash
docker compose version
docker info
```

If Compose prints a version but `docker info` reports that it cannot connect to the Docker daemon, open Docker Desktop and wait for the engine to start. Run `docker info` again in the same terminal before continuing. If it still cannot connect, see [Troubleshooting the Docker daemon](https://docs.docker.com/engine/daemon/troubleshoot/).

## Editorial notes

| Change | Why |
| --- | --- |
| Made “running” part of the requirement | Tells readers what must be true before setup. Having the app installed isn't enough. |
| Gave both commands a purpose | [`docker compose version`](https://docs.docker.com/reference/cli/docker/compose/version/) checks Compose; [`docker info`](https://docs.docker.com/engine/daemon/troubleshoot/) checks the engine connection. |
| Put the recovery step beside the check | Readers can recover without switching pages. The linked Docker guide handles other causes if starting Docker Desktop doesn't help. |
| Kept the patch to the Docker section | Source installation and container commands are unchanged. |

**Review evidence:** The one-file diff passed `git diff --check`, and `git apply --check` passed against the pinned upstream file. Command behavior was checked against Docker’s documentation; an end-to-end Docker Desktop run is not part of this sample.

[Download the Git patch](open-design-docker-preflight.patch) · [View OpenDesign PR #9756](https://github.com/nexu-io/open-design/pull/9756)

The before excerpt and patch context are from the OpenDesign project under the [Apache License 2.0](upstream-license.txt). The after version is the edit submitted to OpenDesign. It has not been merged.
