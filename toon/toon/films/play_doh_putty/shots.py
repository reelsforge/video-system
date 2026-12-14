"""play-doh-putty: combined SHOTS and prewarm."""
from toon.films.play_doh_putty import shots_a, shots_b

SHOTS = shots_a.SHOTS + shots_b.SHOTS


def prewarm():
    shots_a.prewarm()
    shots_b.prewarm()
