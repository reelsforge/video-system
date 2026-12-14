"""play-doh-putty: the whole film."""
from toon.films.pet_rock import cast, gary, props, sets_a, sets_b
from toon.films.play_doh_putty import shots
from toon.films.play_doh_putty.common import film_globals


def _sets():
    sets_a.prewarm(("desk",))
    sets_b.prewarm(("store", "tv"))


globals().update(film_globals(shots.SHOTS, "play_doh_putty.mp4",
                              prewarms=(gary.prewarm, cast.prewarm, props.prewarm, _sets, shots.prewarm)))
