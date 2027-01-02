"""Generated from Smithy shape ``com.amazonaws.xray#ErrorStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_long


class ErrorStatistics(TypedDict, closed=True):
    throttle_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The number of requests that failed with a 429 throttling status code.</p>"""
    other_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The number of requests that failed with untracked 4xx Client Error status codes.</p>"""
    total_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The total number of requests that failed with a 4xx Client Error status code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorStatistics:
    out: ErrorStatistics = {}  # type: ignore[typeddict-item]
    if data.get("ThrottleCount") is not None:
        out["throttle_count"] = data["ThrottleCount"]
    if data.get("OtherCount") is not None:
        out["other_count"] = data["OtherCount"]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    return out
