"""Generated from Smithy shape ``com.amazonaws.polly#GetLexiconInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.lexicon_name


class GetLexiconInput(TypedDict, closed=True):
    name: "capo_polly.types.lexicon_name.LexiconName"
    """<p>Name of the lexicon.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetLexiconInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetLexiconInput:
    out: GetLexiconInput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
