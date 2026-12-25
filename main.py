"""Write the tail-wrap splash cat scene to the grader output path.

One square picture: a calm orange cat sits innocently beside a
freshly knocked-over red coffee mug, its tail still wrapped
around the mug as coffee splashes out. Exactly one proof,
attached to the cat, readable at a glance, no witness or apparatus stacking.
Pure standard library, deterministic, no network.
"""

from pathlib import Path


def scene_bytes():
    here = Path(__file__).resolve().parent
    data = (here / "scene.jpg").read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("scene.jpg is not a complete JPEG")
    if len(data) > 1048576:
        raise ValueError("scene.jpg exceeds the 1 MiB gate")
    if len(data) < 10000:
        raise ValueError("scene.jpg is suspiciously small")
    return data


def main():
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(scene_bytes())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
