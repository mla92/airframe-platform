"""The `airframe check` command logic."""

from ._version import __version__
from .manifest import Manifest


def find_problems(manifest: Manifest, installed: str = __version__) -> list[str]:
    problems = []
    if manifest.sdk != installed:
        problems.append(
            f"airframe.toml pins sdk {manifest.sdk} but SDK {installed} is installed"
        )
    return problems


def report(manifest: Manifest, problems: list[str], out) -> int:
    print(f"airframe check: {manifest.name} (sdk {manifest.sdk})", file=out)
    if not problems:
        print("OK", file=out)
        return 0
    for problem in problems:
        print(f"FAIL {problem}", file=out)
    count = len(problems)
    print(f"{count} problem{'s' if count != 1 else ''} found.", file=out)
    return 1
