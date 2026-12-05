---
name: airframe-migrate
description: Move an Airframe plugin to a newer Airframe SDK version. Use this when an issue or request asks to migrate, upgrade, or bump the SDK version of a plugin repository.
---

# Migrate a plugin to a new Airframe SDK version

Use this skill in a plugin repository. A plugin repository has `airframe.toml` and `plugin.py` at its root.

## Steps

1. Read `airframe.toml`. Note the `sdk` value. This is the current version.
2. Read the release notes and the migration guide for the target version in the
   `airframe-platform` repository: `docs/release-notes/<version>.md` and `docs/migrating-to-v<major>.md`.
3. Find the section for your version change under "Version changes" below. Do what it says.
4. Change the `sdk` line in `airframe.toml` to the target version.
5. Install the SDK for the new version and run the tests.
6. Run `airframe check`. It must pass.
7. Open a pull request. In the description, say what changed and why. Do not change files that the migration does not need.

## Rules

- Keep the change small. A reviewer must be able to read it in a few minutes.
- Do not change test expectations to make tests pass. If a test fails, find out why.
- Do not edit workflow files.

## Version changes

### 1.0.0

First release. There is nothing to migrate.
