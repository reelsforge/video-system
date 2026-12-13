"""million-pixel: the whole film.

    cd toon && PYTHONPATH=. uv run python -m toon.stage.render toon.films.million_pixel.film --workers 4

Writes films/million-pixel/out/million_pixel.mp4 with films/million-pixel/audio/mix.wav (or scratch_mix.wav until the final mix).
"""
from toon.films.pet_rock import gary, props, sets_a
from toon.films.million_pixel import shots
from toon.films.million_pixel.common import film_globals


def _sets():
    sets_a.prewarm(("bar", "desk"))       # add sets_b.prewarm(("beach", "store", "xmas", "tv")) when shots use them


globals().update(film_globals(shots.SHOTS, "million_pixel.mp4",
                              prewarms=(gary.prewarm, props.prewarm, _sets, shots.prewarm)))
