"""play-doh-putty: the whole film.

    cd toon && PYTHONPATH=. uv run python -m toon.stage.render toon.films.play_doh_putty.film --workers 4

Writes films/play-doh-putty/out/play_doh_putty.mp4 with films/play-doh-putty/audio/mix.wav (or scratch_mix.wav until the final mix).
"""
from toon.films.pet_rock import gary, props, sets_a
from toon.films.play_doh_putty import shots
from toon.films.play_doh_putty.common import film_globals


def _sets():
    sets_a.prewarm(("bar", "desk"))       # add sets_b.prewarm(("beach", "store", "xmas", "tv")) when shots use them


globals().update(film_globals(shots.SHOTS, "play_doh_putty.mp4",
                              prewarms=(gary.prewarm, props.prewarm, _sets, shots.prewarm)))
