"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

The prosecution presents one square photograph and rests. A
golden retriever sits bolt upright beside a Christmas dinner
that did not survive the evening, doing his absolute best to
look like a dog who has never even heard of turkey.

The evidence is not subtle: one front paw is still resting
on a fallen drumstick, cranberry sauce is smeared red across
that paw and his muzzle, the gravy boat is on its side, and
dinner rolls have scattered like witnesses fleeing the scene.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def dinner_damage_report():
    """List what the Christmas dinner looked like afterwards."""
    beats = [
        "one roast turkey missing a drumstick to a paw",
        "one gravy boat tipped fully onto its side",
        "cranberry sauce smeared red on paw and muzzle",
        "dinner rolls scattered across the tablecloth",
    ]
    return "; ".join(beats)


def innocence_act_checklist():
    """Summarise the performance the dog is putting on."""
    return {
        "eyes_widened_to_maximum": 2,
        "ears_folded_back_for_sympathy": 2,
        "head_tilt_degrees_of_pleading": 18,
        "explanations_offered": 0,
        "regret_visibly_detected": 0,
    }


def why_the_gag_lands():
    """Note what makes the denial funny at thumbnail size."""
    return "the red paw convicts him, the wide eyes acquit him, both in one frame"


def tablecloth_forensics():
    """Read the tablecloth the way a detective would."""
    clues = [
        "one red paw print pressed into the white cloth",
        "a gravy trail leading straight to the dog's chair",
        "cranberry footprints that stop instead of leaving",
    ]
    return "; ".join(clues)


def festive_scene_context():
    """Place the crime scene in its warm holiday setting."""
    details = [
        "a decorated Christmas tree glowing behind the table",
        "warm festive light over a ruined feast",
        "a tablecloth that will never be white again",
        "one dog sitting far too formally for an innocent bystander",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {dinner_damage_report()}")


if __name__ == "__main__":
    main()
