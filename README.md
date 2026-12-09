# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4Quaranz/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4Quaranz/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A make.fun entry for [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

`main.py` writes the formula — a prompt template, a workflow, the tool chain
with exact settings, and a scene-by-scene application to Milo the Orange Cat
and the Rain Lantern — to `/output/entry.txt`.

The formula locks three things across every scene:

- **Character:** one Milo character sheet (small orange tabby, big green eyes,
  blue knitted scarf), fixed seed 5317 and the same reference image in every
  prompt, with the first frame of each scene checked against the ref sheet.
- **Sound:** one rain loop and one lantern hum (220 Hz) at fixed levels in
  every scene, a single ElevenLabs voice for Milo, and a piano bed mastered
  to -14 LUFS.
- **Look:** 9:16, 24 fps, Pixar-style 3D, warm light, motion settings that
  stay smooth from the first rainy street to the lantern's glow.

## Run

```sh
python3 main.py   # writes /output/entry.txt (1-1000 chars, deterministic)
```

## License

MIT — see [LICENSE](LICENSE).
