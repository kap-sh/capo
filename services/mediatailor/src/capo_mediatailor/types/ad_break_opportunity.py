"""Generated from Smithy shape ``com.amazonaws.mediatailor#AdBreakOpportunity``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__long


class AdBreakOpportunity(TypedDict, closed=True):
    offset_millis: "capo_mediatailor.types.__long.__long"
    """<p>The offset in milliseconds from the start of the VOD source at which an ad marker was detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdBreakOpportunity:
    out: AdBreakOpportunity = {}  # type: ignore[typeddict-item]
    if data.get("OffsetMillis") is not None:
        out["offset_millis"] = data["OffsetMillis"]
    else:
        out["offset_millis"] = 0
    return out
