# Migrating to SDK 2.0.0

SDK 2.0.0 has one breaking change: **a plugin must declare the permissions it uses.**
Read [permissions.md](permissions.md) for the full rules.

## Who must migrate

Every plugin that uses SDK 1.x. A plugin on SDK 1.x keeps working until you change its `sdk` pin.
Nothing changes in your repository until you merge a change.

## Steps

1. Find every permission the plugin uses. Check all plugin code, including helper functions.
2. Add them to `airframe.toml`, and change `sdk` to `"2.0.0"`:

   ```toml
   name = "my-plugin"
   sdk = "2.0.0"
   permissions = ["logs:read"]
   ```

3. Install SDK 2.0.0 and run your tests.
4. Run `airframe check`. It must pass.

You do not need to change your plugin code or your tests. The API is the same as in 1.x.

## Why did I get a pull request?

The Airframe team opens one issue in each plugin repository when we ship a release that needs
a change in your plugin. The issue is assigned to the Copilot coding agent. The agent reads your
code and opens a pull request with the migration.

For SDK 2.0.0 the pull request does two things:

- It changes `sdk` in `airframe.toml` from `1.0.0` to `2.0.0`.
- It adds a `permissions` list with the permissions your plugin uses.

The pull request does not change what your plugin does. A person on your team must review it.
The agent does not merge anything. If CI passes and the list looks right, you can merge it.
If you do not merge it, your plugin stays on SDK 1.x.

## Check the pull request

- Does `permissions` list only what the plugin really uses?
- Is every permission explained in the pull request description, with the file and line?
- Does CI pass (tests and `airframe check`)?

If a permission is used only inside a helper function, the description should say so.
