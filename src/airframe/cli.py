"""The `airframe` command."""

import argparse
import sys

from ._version import __version__
from .check import find_problems, report
from .errors import AirframeError
from .manifest import find_root, load_manifest


def _version(args) -> int:
    print(f"airframe {__version__}")
    return 0


def _info(args) -> int:
    manifest = load_manifest(find_root(args.path))
    print(f"plugin:        {manifest.name}")
    print(f"sdk pinned:    {manifest.sdk}")
    print(f"sdk installed: {__version__}")
    print(f"permissions:   {', '.join(manifest.permissions) or '(none)'}")
    return 0


def _check(args) -> int:
    manifest = load_manifest(find_root(args.path))
    return report(manifest, find_problems(manifest), sys.stdout)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="airframe")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("version", help="print the installed SDK version").set_defaults(run=_version)
    for name, run, text in (
        ("info", _info, "show the plugin manifest"),
        ("check", _check, "check the manifest and the permissions the code uses"),
    ):
        command = commands.add_parser(name, help=text)
        command.add_argument("path", nargs="?", default=None, help="plugin folder (default: current folder)")
        command.set_defaults(run=run)
    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except AirframeError as err:
        print(f"airframe: {err}", file=sys.stderr)
        return 2
