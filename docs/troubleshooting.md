# Troubleshooting

## `PermissionDenied: plugin 'x' used 'logs:read' but did not declare it`

**Cause:** the plugin called a service, and `airframe.toml` does not list the permission.

**Fix:** add the permission named in the message to `permissions` in `airframe.toml`.

```toml
permissions = ["logs:read"]
```

## `airframe check` says `used but not declared: notify:send (helpers.py:4)`

**Cause:** the code uses `notify:send`, and `airframe.toml` does not list it.
The file and line tell you where. It is often a helper function, not `plugin.py`.

**Fix:** add the permission to `airframe.toml`. Run `airframe check` again.

## `airframe check` says `declared but not used: tickets:write`

**Cause:** `airframe.toml` lists a permission, but no plugin code uses it.

**Fix:** remove the permission. A plugin should have only the permissions it needs.
If you removed code that used it, this is expected.

## `airframe.toml pins sdk 2.0.0 but SDK 1.0.0 is installed`

**Cause:** the pin and the installed SDK are different versions.

**Fix:** install the SDK version that `airframe.toml` asks for, then run the check again.

## `unknown permission 'logs:write'`

**Cause:** the name is not a permission. Check the spelling.

**Fix:** use a name from [permissions.md](permissions.md).

## I got a pull request I did not expect

See "Why did I get a pull request?" in [migrating-to-v2.md](migrating-to-v2.md).
