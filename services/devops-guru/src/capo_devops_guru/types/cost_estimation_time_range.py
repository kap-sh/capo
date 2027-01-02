"""Generated from Smithy shape ``com.amazonaws.devopsguru#CostEstimationTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.timestamp


class CostEstimationTimeRange(TypedDict, closed=True):
    start_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p>The start time of the cost estimation.</p>"""
    end_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p>The end time of the cost estimation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CostEstimationTimeRange:
    out: CostEstimationTimeRange = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_devops_guru.types.timestamp

        out["start_time"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_devops_guru.types.timestamp

        out["end_time"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["EndTime"]
        )
    return out
