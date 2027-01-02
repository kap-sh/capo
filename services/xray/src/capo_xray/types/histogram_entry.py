"""Generated from Smithy shape ``com.amazonaws.xray#HistogramEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_xray.types.double
    import capo_xray.types.integer


class HistogramEntry(TypedDict, closed=True):
    value: "capo_xray.types.double.Double"
    """<p>The value of the entry.</p>"""
    count: "capo_xray.types.integer.Integer"
    """<p>The prevalence of the entry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HistogramEntry:
    out: HistogramEntry = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    else:
        out["value"] = 0
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    return out
