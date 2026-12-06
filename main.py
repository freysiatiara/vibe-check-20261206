"""Vibe Check entry: one Python file that writes one joke about itself.

The whole codebase is this file. Its job is to write a single funny,
specific sentence naming the vibe of the codebase that wrote it, to the
output path the grader reads.
"""

import os

LINE = (
    "Our repo's vibe: a Python file that writes one joke about itself, "
    "then chmods the punchline to 0644 so the grader can read it."
)


def resolve_output_path():
    """Resolve where entry.txt goes, in priority order."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 199:
        raise SystemExit("line must be 1-199 characters")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Read-back check: what landed on disk must be byte-identical to LINE.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: output differs from LINE")


if __name__ == "__main__":
    main()
