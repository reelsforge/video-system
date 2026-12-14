"""post-it-note: the whole film."""
from toon.films.pet_rock import cast, gary, props, sets_a, sets_b
from toon.films.post_it_note import shots
from toon.films.post_it_note.common import film_globals


def _sets():
    sets_a.prewarm(("bar", "desk"))
    sets_b.prewarm(("store",))


globals().update(film_globals(shots.SHOTS, "post_it_note.mp4",
                              prewarms=(gary.prewarm, cast.prewarm, props.prewarm, _sets, shots.prewarm)))
