"""Write the umbrella's one-line excuse to the output folder."""

import os
import sys

LINE = (
    "You pressed my auto-open button in a packed elevator at 8:03, "
    "I speared a stranger's tote, he yelled 'assault,' so I hid in "
    "the lobby stand \u2014 I'm not doing time for your thumb."
)


def output_dir():
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise SystemExit("no writable output directory")


def main():
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 280:
        raise SystemExit("line length out of range")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    if "http://" in line or "https://" in line or "www." in line:
        raise SystemExit("line must not contain links")
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
