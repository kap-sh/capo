"""Generated from Smithy shape ``com.amazonaws.xray#RequestImpactStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_long


class RequestImpactStatistics(TypedDict, closed=True):
    fault_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The number of requests that have resulted in a fault,</p>"""
    ok_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The number of successful requests.</p>"""
    total_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The total number of requests to the service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RequestImpactStatistics:
    out: RequestImpactStatistics = {}  # type: ignore[typeddict-item]
    if data.get("FaultCount") is not None:
        out["fault_count"] = data["FaultCount"]
    if data.get("OkCount") is not None:
        out["ok_count"] = data["OkCount"]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    return out
