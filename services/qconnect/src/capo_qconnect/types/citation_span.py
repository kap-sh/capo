"""Generated from Smithy shape ``com.amazonaws.qconnect#CitationSpan``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.citation_span_offset


class CitationSpan(TypedDict, closed=True):
    begin_offset_inclusive: (
        "capo_qconnect.types.citation_span_offset.CitationSpanOffset"
    )
    """<p>Where the text with a citation starts in the generated output.</p>"""
    end_offset_exclusive: "capo_qconnect.types.citation_span_offset.CitationSpanOffset"
    """<p>Where the text with a citation ends in the generated output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CitationSpan) -> dict:
    out: dict = {}
    out["beginOffsetInclusive"] = value.get("begin_offset_inclusive", 0)
    out["endOffsetExclusive"] = value.get("end_offset_exclusive", 0)
    return out


def _deserialize_json(data: dict) -> CitationSpan:
    out: CitationSpan = {}  # type: ignore[typeddict-item]
    if data.get("beginOffsetInclusive") is not None:
        out["begin_offset_inclusive"] = data["beginOffsetInclusive"]
    else:
        out["begin_offset_inclusive"] = 0
    if data.get("endOffsetExclusive") is not None:
        out["end_offset_exclusive"] = data["endOffsetExclusive"]
    else:
        out["end_offset_exclusive"] = 0
    return out
