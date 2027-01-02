"""Generated from Smithy shape ``com.amazonaws.polly#GetLexiconInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.lexicon_name


class GetLexiconInput(TypedDict, closed=True):
    name: "capo_polly.types.lexicon_name.LexiconName"
    """<p>Name of the lexicon.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLexiconInput) -> dict:
    out: dict = {}
    return out
