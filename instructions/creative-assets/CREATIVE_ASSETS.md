<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 1a999c15-15fd-4886-ba07-41d9b7e38c27
Created: 2026
-->

<!-- AGENT: Target guide for creative asset generation repositories: briefs, prompts, local tools, Homebrew dependencies, provenance, and review. -->

# Creative assets

## Target scope

Repositories that create icons, images, audio, video, and other media from written briefs.
The work uses Python and Shell tools, Markdown briefs, configuration files, and command-line tools installed with Homebrew.
This target does not select a website, a browser bundle, or a server. Select those targets separately when the repository contains them.

## Topic references

| Work in scope | Existing guidance |
| --- | --- |
| Shared repository layout and commands | [REPO.md](../REPO.md) |
| Python generation, catalog, and review tools | [PYTHON.md](../python/PYTHON.md) |
| Shell entry points and BATS tests | [SHELL.md](../shell/SHELL.md) |
| Command-line behavior of local tools | [TOOLS.md](../tools/TOOLS.md#tool-stack) |
| Brief and document writing | [LANGUAGE.md](../LANGUAGE.md) |
| Model and provider credentials | [SECRET_HANDLING.md](../SECRET_HANDLING.md) |
| Local or hosted model use | [AIML_SECURITY.md](../AIML_SECURITY.md) |
| Publishing selected files as static assets | [STATIC_ASSETS.md](../static-assets/STATIC_ASSETS.md) |

## Recommended source layout

For a new asset collection, use `src/assets/<collection-name>/`, even when the repository has one collection.
Apply the [shared folder convention](../REPO.md#folder-and-file-structure). Preserve existing configured source paths.

```text
src/assets/<collection-name>/
    briefs/                Markdown briefs: purpose, audience, constraints, sizes, and acceptance criteria
    prompts/               Generated or authored prompts, one file per request
    references/            Reference material with its source and license terms
    tools/                 Python and Shell tools owned by this collection
    config/                Model settings, export sizes, and other validated configuration
output/<collection-name>/  Retained media: reviewed masters and selected exports
reviews/<collection-name>/ Review records for retained media
local/                     Ignored drafts, experiments, and model scratch files
build/                     Ignored release tree assembled from approved files
```

Keep repository-wide tools in root `scripts/` and tests in root `test/`.
Keep a collection's own tools with that collection.
Never treat `local/` or `build/` as a source of truth.

## Homebrew tools

Declare every command-line tool from Homebrew in a root `Brewfile`. Examples include ImageMagick, resvg, FFmpeg, and Git LFS.
Add a short comment that names the command each entry supplies.
Start `build.sh` and `test.sh` with `brew bundle check --file=Brewfile`. When it fails, name the missing tools and exit with a nonzero status.
Never run `brew install`, `brew upgrade`, or `brew bundle install` without the owner's approval. Report the exact command instead.
Record the tool versions that you verified in PROJECT.md. A change in a major version requires the export checks to run again.
List applications that Homebrew does not install, such as local model applications, as manual prerequisites in PROJECT.md.
Python packages belong in the project's Python environment and lockfile, not in the Brewfile.

## Briefs, prompts, and configuration

Write each brief before you generate media for it. A brief states the use, the audience, the format, the sizes, and the acceptance criteria.
For media made for a launch, start from the [launch kit](../documents/gtm/launch-kit.md) and [video script](../documents/gtm/video-script.md) templates.
Keep usage metadata, such as placement and file names, out of model prompts unless the brief requires it.
Generate prompts from briefs with a tool when there are many requests. Commit the generated prompts so that a review can compare them.
Validate configuration files when they load. Reject unknown keys and out-of-range values with an error that names the file and the field.

## Generation and provenance

Prefer local models. An external provider needs explicit configuration and the owner's approval. Never fall back to one automatically.
Record these facts for each retained file: the brief, the prompt, the model and its version, the seed, the settings, and the tool versions.
Store the record beside the review decision, not inside the media file.
Make exports deterministic. The same master and settings must produce the same files.
Keep candidates in `local/` until the owner selects one. Move only selected files to `output/`.

## Review and publication

Each review record holds the decision, the reviewer, the date, and hashes of the inputs and outputs.
A change to a reviewed input or output must block publication until a new review.
Never infer approval from an existing file, a past publication, or a file name.
Ask the owner before you apply a new style to a large batch. Show samples first.
A release contains only approved files and an inventory of their public names and hashes.
A build or a dry run does not authorize deployment. Publication needs a separate, explicit owner decision.

## Files, licenses, and storage

Reference material keeps its own license. Record the source and terms beside each file, and list them in THIRD_PARTY_NOTICES.md.
Do not use material with unknown terms as a reference for published work.
Store large audio and video files with Git LFS. Add the LFS rules before you commit the first such file.
Keep model weights, caches, and provider credentials outside the repository.

## Testing

Test prompt generation, configuration validation, seed handling, exports, and review state with fixtures.
Tests must pass without network access, model access, or a hosting account.
Test the Shell entry points with BATS, including the missing-tool path of `brew bundle check`.
