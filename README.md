# Dog Pretending It Never Touched the Sofa Cushion

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/galendra-alaric/innocent-dog-cushion/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/galendra-alaric/innocent-dog-cushion/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

Entry for the [make.fun](https://make.fun) bounty "One Image: Dog Pretending
It Never Touched the Sofa Cushion"
(https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1).

A golden retriever sits perfectly upright in the middle of an exploded sofa
cushion, fluff everywhere, wearing its most innocent face.

`main.py` copies the shipped 1024×1024 picture (`assets/entry.jpg`) to
`/output/entry.png` for the judge.

MIT licensed; see `LICENSE`.

## Why it works at a glance

Three beats, one frame: the dog's proud, upright, front-paws-together pose
and direct innocent stare sell the denial; the ripped sofa and cushion
carcasses behind it tell the crime; and the evidence it cannot explain away
— fluff still flying, clumps stuck on its head and ears, one piece perched
on its nose — is the punchline. It is sitting in the middle of the fluff
explosion as if the cushion simply did that on its own.

## Thumbnail and composition check

Judged at gallery-thumbnail size, the frame still reads in under a second.
The dog owns the vertical centre axis and faces the camera head-on, so the
face — the part that carries the joke — is the first thing found. Its warm
golden coat separates cleanly from the grey sofa and the white fluff on
both sides, keeping the silhouette intact when the image is shrunk; the
fluff clump on the nose and the pieces stuck to its head stay visible as
bright accents that say "guilty" without any caption. The living-room
background (lamp, framed picture, plants) is busier than a studio backdrop,
but it sits at the edges and behind the sofa line, so it frames the scene
instead of competing with the subject. The ripped cushions left and right
balance each other around the dog, and the fluff field across the floor
leads the eye back to the paws. No crop or re-generation was needed: the
composition already survives downscaling.

## Output validation

`main.py` refuses to ship a picture the gate would reject. Before copying,
it checks that `assets/entry.jpg` is non-empty and at most 1 MiB, that it
is a whole JPEG (SOI magic up front, EOI marker at the tail), and — by
walking the JPEG marker segments with a small standard-library parser —
that the Start-Of-Frame (SOF) header declares exactly 1024×1024 pixels.
Any mismatch aborts with a clear message instead of writing output, so a
wrong-sized or truncated replacement asset cannot slip through silently.
On success it prints the byte size and the verified dimensions.
