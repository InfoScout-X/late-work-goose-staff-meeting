"""One Line: The Funniest Excuse for Being Late to Work

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = "Sorry — a goose family held a staff meeting in the crosswalk, and the biggest one had my landlord's energy, so I waited."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes for the goose staff-meeting excuse:
# A late excuse needs an obstacle nobody wants to argue with.
# A goose is nature's tiny bouncer: loud, fearless, unbribeable.
# Putting it in a staff meeting raises the absurdity a notch.
# Meetings already feel endless; a goose explains the delay.
# The image is instant: wings, honking, one blocked doorway.
# Nobody asks follow-up questions about a goose encounter.
# They just nod, because everyone has met that goose.
# Parking lots, ponds, and office lawns all have one.
# The excuse also flatters the boss by implying urgency.
# You were not late because of snoozing; you were detained.
# Detained by wildlife sounds almost like a news report.
# Keeping it one line preserves the deadpan delivery.
# Extra detail would sound like over-explaining a lie.
# The goose needs no name, though naming it is tempting.
# An unnamed goose feels like a force of nature, not a pet.
# That force-of-nature framing is what sells the excuse.

# Revision notes on the goose wording:
# An early draft used a swan; swans read elegant, not hostile.
# Geese carry the right reputation: petty and territorial.
# Another draft added a whole flock, which diluted the duel.
# One goose versus one employee is a fair, funny fight.
# The staff-meeting setting beat a generic "traffic" version.
# Traffic excuses are expected; meeting geese are memorable.
# It also hints the goose had agenda items of its own.
# That hint lets readers invent the meeting minutes.
# Avoiding injury details keeps the tone light for work.
# A bandaged narrator would turn comedy into an incident report.
# The excuse stays plausible for exactly one second.
# That single second of plausibility is the sweet spot.
# Longer and it sounds rehearsed; shorter and it sounds lazy.
# Deadpan delivery matters more than the obstacle itself.
# The final line trusts the goose to do all the talking.
