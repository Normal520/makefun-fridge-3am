"""One Image: The Fridge at 3 A.M.

The joke, in one frame: at 3 a.m. the leftovers hold a secret meeting.
Three leftover containers huddle around a single candle like conspirators
around a campfire, the milk bottle stands lookout with a finger to its
lips ("shh — someone's coming"), and the chocolate cake behind them,
already missing a slice and covered in crumbs, smiles innocently as if
nobody will notice. Cold blue fridge light against the warm candle and
the sliver of kitchen light through the cracked door sells the
"secret night life" in about two seconds, even as a thumbnail: big
silhouettes, worried faces, one clear scene, no text anywhere.

Running this file copies the bundled entry.png to /output/entry.png.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"bundled image missing: {src}")
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    # Copy via a temp name in the same directory so /output/entry.png is
    # never left half-written if the run is interrupted.
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
