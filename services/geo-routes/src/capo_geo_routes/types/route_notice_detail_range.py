"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteNoticeDetailRange``."""

from typing_extensions import NotRequired, TypedDict


class RouteNoticeDetailRange(TypedDict, closed=True):
    min: NotRequired["int"]
    """<p>Minimum value for the range.</p>"""
    max: NotRequired["int"]
    """<p>Maximum value for the range.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteNoticeDetailRange:
    out: RouteNoticeDetailRange = {}  # type: ignore[typeddict-item]
    if data.get("Min") is not None:
        out["min"] = data["Min"]
    if data.get("Max") is not None:
        out["max"] = data["Max"]
    return out
