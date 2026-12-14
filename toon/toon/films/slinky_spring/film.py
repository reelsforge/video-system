"""slinky-spring: the whole film."""
from toon.films.pet_rock import cast, gary, props, sets_a, sets_b
from toon.films.slinky_spring import shots
from toon.films.slinky_spring.common import film_globals


def _sets():
    sets_a.prewarm(("desk",))
    sets_b.prewarm(("store", "tv"))


globals().update(film_globals(shots.SHOTS, "slinky_spring.mp4",
                              prewarms=(gary.prewarm, cast.prewarm, props.prewarm, _sets, shots.prewarm)))
