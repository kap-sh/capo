"""Generated from Smithy shape ``com.amazonaws.iot#PercentPair``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.percent
    import capo_iot.types.percent_value


class PercentPair(TypedDict, closed=True):
    percent: "capo_iot.types.percent.Percent"
    """<p>The percentile.</p>"""
    value: "capo_iot.types.percent_value.PercentValue"
    """<p>The value of the percentile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PercentPair:
    out: PercentPair = {}  # type: ignore[typeddict-item]
    if data.get("percent") is not None:
        out["percent"] = float(data["percent"])
    else:
        out["percent"] = 0
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    return out
