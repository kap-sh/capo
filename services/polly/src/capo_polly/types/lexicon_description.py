"""Generated from Smithy shape ``com.amazonaws.polly#LexiconDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.lexicon_attributes
    import capo_polly.types.lexicon_name


class LexiconDescription(TypedDict, closed=True):
    name: NotRequired["capo_polly.types.lexicon_name.LexiconName"]
    """<p>Name of the lexicon.</p>"""
    attributes: NotRequired["capo_polly.types.lexicon_attributes.LexiconAttributes"]
    """<p>Provides lexicon metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LexiconDescription:
    out: LexiconDescription = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Attributes") is not None:
        import capo_polly.types.lexicon_attributes

        out["attributes"] = capo_polly.types.lexicon_attributes._deserialize_json(
            data["Attributes"]
        )
    return out
