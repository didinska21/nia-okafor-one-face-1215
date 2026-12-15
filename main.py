"""One formula, same face: the Nia Okafor lock.

Two verbatim anchors (face + look), slots for scene/pose/wardrobe/
camera, an approved reference sheet, three proof scenes, and a
10-second QC that tells drift from a broken anchor.
"""

from pathlib import Path

ENTRY = """ONE FACE, THREE ROOMS, ZERO DRIFT — the Nia Okafor formula.
ANCHOR (copy exactly): 'Nia Okafor, 31, round face, high cheekbones, almond dark eyes, short natural afro with a copper streak at the front, gap between front teeth, gold hoop in left ear only, deep brown skin.'
LOOK (copy exactly): 'Bold risograph, grainy ink, coral #FF6B4A/plum #4A2545/sand #EAD9B0, flat frontal light, one hard shadow left, poster composition.'
SLOTS (change ONLY these): {scene} {pose: facing camera, slight smile} {wardrobe: plum blazer} {camera: straight-on chest-up}. All else frozen. Sheet: approved front+side ref, weight high. Seed 3109; negative: straightened hair, closed gap, second earring, pastels, glamour light.
PROOF: 1) Nia presenting in a coral studio. 2) Nia cycling past plum shopfronts. 3) Nia cooking in a sand kitchen, laughing.
QC 10 SECONDS: copper streak? Gap teeth? One hoop, left ear? Shadow falls left? Coral/plum/sand? Fail one = reroll seed; fail two = anchor got edited, restore it."""

TARGET = Path("/output/entry.txt")


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    publish()
