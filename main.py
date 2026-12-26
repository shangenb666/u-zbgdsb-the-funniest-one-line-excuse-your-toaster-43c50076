"""One-line toaster excuse: 131 chars / 131 bytes (cap 160).

Single mechanism, inside the 98-134 byte excuse band: a daily dial
asymmetry the owner personally causes (6 for Ben's 'proper toast',
2 for her own), named people, a quoted phrase, and a closing threat
that stays unexecuted -- the toaster holds the secret, it has not
told Ben yet. The stakes are the couple, not a workplace.
"""

import os
import stat

ENTRY = (
    "I burned yours, Claire: 6 for Ben's 'proper toast,' 2 for yours "
    "daily; turn me past 3 again and I'll tell him whose slice this was."
)


def write_entry(directory, name, text):
    path = os.path.join(directory, name)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except PermissionError:
        pass
    return path


def main():
    assert len(ENTRY) == 131, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 131
    assert 98 <= len(ENTRY) <= 134
    assert len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.startswith("I burned yours, Claire:")
    assert ENTRY.endswith("whose slice this was.")
    # The threat must stay unexecuted: future tense, never "I told him".
    assert "I'll tell him" in ENTRY and "I told him" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_entry(output_dir, "entry.txt", ENTRY)
    write_entry(output_dir, "entry", ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
