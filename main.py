import os

PLACARD_TEXT = (
    "Ceiling-mounted ionization alarm (ca. 2026), built to detect house fires, "
    "though primary sources confirm its chief role was emitting one sharp "
    "chirp at 03:14 until struck with a broom."
)


def emit_placard() -> None:
    assert 1 <= len(PLACARD_TEXT) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLACARD_TEXT)


if __name__ == "__main__":
    emit_placard()
