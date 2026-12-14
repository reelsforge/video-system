"""slinky-spring: the whole film.

    cd toon && PYTHONPATH=. uv run python -m toon.stage.render toon.films.slinky_spring.film --workers 4

Writes films/slinky-spring/out/slinky_spring.mp4 with films/slinky-spring/audio/mix.wav (or scratch_mix.wav until the final mix).
"""
from toon.films.pet_rock import gary, props, sets_a
from toon.films.slinky_spring import shots
from toon.films.slinky_spring.common import film_globals


def _sets():
    sets_a.prewarm(("bar", "desk"))       # add sets_b.prewarm(("beach", "store", "xmas", "tv")) when shots use them


globals().update(film_globals(shots.SHOTS, "slinky_spring.mp4",
                              prewarms=(gary.prewarm, props.prewarm, _sets, shots.prewarm)))
