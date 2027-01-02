"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#Span``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_accessanalyzer.types.position


class Span(TypedDict, closed=True):
    start: "capo_accessanalyzer.types.position.Position"
    """<p>The start position of the span (inclusive).</p>"""
    end: "capo_accessanalyzer.types.position.Position"
    """<p>The end position of the span (exclusive).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Span:
    out: Span = {}  # type: ignore[typeddict-item]
    if data.get("start") is not None:
        import capo_accessanalyzer.types.position

        out["start"] = capo_accessanalyzer.types.position._deserialize_json(
            data["start"]
        )
    else:
        raise DeserializationError("Span.start required")
    if data.get("end") is not None:
        import capo_accessanalyzer.types.position

        out["end"] = capo_accessanalyzer.types.position._deserialize_json(data["end"])
    else:
        raise DeserializationError("Span.end required")
    return out
