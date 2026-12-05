---
name: airframe-migrate
description: Move an Airframe plugin to a newer Airframe SDK version. Use this when an issue or request asks to migrate, upgrade, or bump the SDK version of a plugin repository.
---

# Migrate a plugin to a new Airframe SDK version

Use this skill in a plugin repository. A plugin repository has `airframe.toml` and `plugin.py` at its root.

## Steps

1. Read `airframe.toml`. Note the `sdk` value. This is the current version.
2. If you can read the `airframe-platform` repository, read `docs/release-notes/<version>.md` and
   `docs/migrating-to-v<major>.md` for the target version. If you cannot, the section below has what you need.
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

### 1.x to 2.0.0

SDK 2.0.0 requires every plugin to declare the permissions it uses in `airframe.toml`.
The runtime denies a permission that is not declared. The plugin code and tests do not change.

1. Find every permission the plugin uses. Read all plugin Python files, not only `plugin.py`.
   Do not read the tests. A permission is used when code calls `<name>.<service>.<method>(...)`,
   for example `ctx.logs.read(...)`.
2. Look for helper functions. If an operation passes `ctx` to a helper, read the helper.
   A permission that is used only inside a helper must still be declared.
3. Map each call to its permission with this table:

   | Call | Permission |
   |---|---|
   | `.logs.read(` | `logs:read` |
   | `.metrics.read(` | `metrics:read` |
   | `.tickets.read(` | `tickets:read` |
   | `.tickets.create(` | `tickets:write` |
   | `.notify.send(` | `notify:send` |

4. In `airframe.toml`, set `sdk = "2.0.0"` and add a `permissions` list.
   List only permissions the code uses, once each. Example:

   ```toml
   name = "my-plugin"
   sdk = "2.0.0"
   permissions = ["logs:read", "notify:send"]
   ```

5. Run the tests and `airframe check`. `airframe check` fails if a used permission is missing
   from the list (`used but not declared`) or if a listed permission is not used (`declared but not used`).
6. In the pull request description, list each permission with the file and line where it is used.
   Say clearly when a permission is used only through a helper function.
   Say that a person must review the change.

### 1.0.0

First release. There is nothing to migrate.
