# It Was Like That

Entry for "Deny Everything: The Golden Retriever Sofa Cushion Contest".

A golden retriever sits bolt upright in the middle of the sofa, exactly
where the centre cushion used to be. The cushion is now torn mustard
fabric flaps, stuffing mounded around his waist, fluff drifting through
the air, drifts on the floor, a crooked picture frame, a crooked clock —
and one damning tuft stuck to the top of his head. His expression,
half-lidded and staring straight at the camera, says it all: nothing
happened here.

## How it works

`main.py` draws the whole cartoon procedurally with Pillow: bold dark
outlines, a limited punchy palette (deep teal wall, coral sofa, mustard
wreckage, golden dog, white fluff), symmetrical staging with the dog
large and centred. It renders at 2x supersampling and downscales with
Lanczos for clean edges. Deterministic — fixed seeds for every fluff
puff, so every run produces the identical image.

## Run

```sh
python3 main.py
```

Writes a 1024x1024 PNG to `/output/entry.png` (well under 1 MiB).
Requires Pillow (`pip install pillow`).
