"""post-it-note: combined SHOTS and prewarm."""
from toon.films.post_it_note import shots_a, shots_b

SHOTS = shots_a.SHOTS + shots_b.SHOTS


def prewarm():
    shots_a.prewarm()
    shots_b.prewarm()
