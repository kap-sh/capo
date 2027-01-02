"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ConfidenceInterval``."""

from typing_extensions import NotRequired, TypedDict


class ConfidenceInterval(TypedDict, closed=True):
    lower: NotRequired["float"]
    """<p>The lower bound of the confidence interval.</p>"""
    upper: NotRequired["float"]
    """<p>The upper bound of the confidence interval.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfidenceInterval:
    out: ConfidenceInterval = {}  # type: ignore[typeddict-item]
    if data.get("lower") is not None:
        out["lower"] = float(data["lower"])
    if data.get("upper") is not None:
        out["upper"] = float(data["upper"])
    return out
