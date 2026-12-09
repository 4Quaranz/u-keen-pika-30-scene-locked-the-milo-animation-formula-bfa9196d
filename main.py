#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula to /output/entry.txt (gate: 1-1000 UTF-8 chars).
Deterministic: same bytes on every run.
"""
import os

FORMULA = """FORMULA: ONE CAT, ONE HUM, ONE LOOK.
LOCKS: Milo=small orange tabby, big green eyes, blue knitted scarf, round ears, short tail. Seed 5317 + ref milo_ref.png in EVERY prompt; check first frame vs ref sheet.
TEMPLATE: '[STYLE] [MILO+seed5317+ref] [ACTION] [SETTING] [LIGHT] [CAMERA] --ar 9:16 --fps 24'.
LOOK: 9:16 24fps Pixar 3D; warm gold key + cool blue rain rim; slow dolly-in, eye-level.
SOUND: rain loop -18dB + lantern hum 220Hz -24dB in EVERY scene; one voice 'Milo-soft' (ElevenLabs stability 0.45, similarity 0.80); piano bed; master -14 LUFS.
CHAIN: script(ChatGPT) > ref sheet(Midjourney) > video(Runway Gen-4, seed 5317, ref) > voice(ElevenLabs) > edit(CapCut).
SCENES: S1 rainy street, lantern unlit, rain loud. S2 lantern glows warm gold, hum rises. S3 rain turns to sparkles, hum steady. S4 Milo shares light with friends under one umbrella, same seed/ref/voice.
CARRY-OVER: reuse seed, ref, voice ID, style line verbatim; re-render on scarf, eye or light drift."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")

if __name__ == "__main__":
    main()
