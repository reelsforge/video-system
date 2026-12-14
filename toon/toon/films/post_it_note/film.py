"""post-it-note: the whole film.

    cd toon && PYTHONPATH=. uv run python -m toon.stage.render toon.films.post_it_note.film --workers 4

Writes films/post-it-note/out/post_it_note.mp4 with films/post-it-note/audio/mix.wav (or scratch_mix.wav until the final mix).
"""
from toon.films.pet_rock import gary, props, sets_a
from toon.films.post_it_note import shots
from toon.films.post_it_note.common import film_globals


def _sets():
    sets_a.prewarm(("bar", "desk"))       # add sets_b.prewarm(("beach", "store", "xmas", "tv")) when shots use them


globals().update(film_globals(shots.SHOTS, "post_it_note.mp4",
                              prewarms=(gary.prewarm, props.prewarm, _sets, shots.prewarm)))
