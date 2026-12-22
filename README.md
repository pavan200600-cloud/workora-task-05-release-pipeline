# Release Pipeline to GitHub Container Registry

Workora Labs DevOps Internship - Task 5

## What this project does

When a version tag such as `v1.1.0` is pushed, GitHub Actions builds the
Docker image from the Dockerfile and publishes it to GitHub Container
Registry (GHCR) with two tags: the version tag and `latest`.

The workflow uses only the built-in `GITHUB_TOKEN`. No personal password
or personal access token is stored in this repository.

The version is passed into the image as the `APP_VERSION` build argument,
so the app's `/version` page shows the release number.

## Image

```text
ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline
```

## How a release works

1. Commit the code to `main`.
2. Create and push a version tag, for example `v1.1.0`.
3. The release workflow in `.github/workflows/release.yml` runs only for
   tags matching `v*.*.*`.
4. GitHub Actions logs in to `ghcr.io` with `GITHUB_TOKEN`, builds the
   image with `APP_VERSION` set to the tag, and pushes
   `ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline:v1.1.0`
   and the `latest` tag.
5. A GitHub Release is created for the same tag with short release notes.

## Run a released image

```powershell
docker pull ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline:v1.2.0
docker run -d --name task5-app -p 8000:8000 ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline:v1.2.0
Invoke-RestMethod http://localhost:8000/version
Invoke-RestMethod http://localhost:8000/health
```

## Rollback plan

If `v1.2.0` fails, go back to the previous working release `v1.1.0`.
The old image stays in GHCR, so rollback does not need a rebuild:

```powershell
# 1. Stop and remove the broken v1.2.0 container
docker stop task5-app
docker rm task5-app

# 2. Pull the previous working image
docker pull ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline:v1.1.0

# 3. Run the previous version on the same port
docker run -d --name task5-app -p 8000:8000 ghcr.io/pavan200600-cloud/workora-task-05-release-pipeline:v1.1.0

# 4. Verify the rollback
Invoke-RestMethod http://localhost:8000/version
Invoke-RestMethod http://localhost:8000/health
```

Expected `/version` output after rollback: `v1.1.0`.

## Technologies

- Docker and GitHub Container Registry (GHCR)
- GitHub Actions
- Python, Flask, Gunicorn

## What I learned

- Continuous delivery: every release is built the same way by automation
- Semantic version tags such as `v1.1.0` and `v1.2.0`
- Publishing images with the built-in `GITHUB_TOKEN`
- Passing the version into the image so `/version` proves what is running
- Rollback by re-running the previous image tag
<!-- TASK5-RELEASE-NOTES -->
## Release notes

- `v1.1.0` - First release. GitHub Actions builds the Docker image and
  publishes it to GHCR with the version tag and `latest`. `/version`
  shows `v1.1.0`.
- `v1.2.0` - Second release with an updated app message. Same pipeline,
  `/version` shows `v1.2.0`. If it fails, roll back to `v1.1.0` using
  the rollback plan above.
<!-- TASK5-SCREENSHOTS -->
## Verification Screenshots

Both released images pulled from GHCR and running:

![Both versions](screenshots/01-both-versions.png)

`/version` page of the v1.2.0 image:

![Version browser](screenshots/02-version-browser.png)

Rollback proof, back to v1.1.0 on the same port:

![Rollback proof](screenshots/03-rollback-proof.png)