"""Generated from Smithy shape ``com.amazonaws.batch#FairshareUtilizationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.fairshare_capacity_utilization_list
    import capo_batch.types.long


class FairshareUtilizationDetail(TypedDict, closed=True):
    active_share_count: NotRequired["capo_batch.types.long.Long"]
    """<p>The total number of active shares in the fairshare scheduling job queue that are currently utilizing capacity.</p>"""
    top_capacity_utilization: NotRequired[
        "capo_batch.types.fairshare_capacity_utilization_list.FairshareCapacityUtilizationList"
    ]
    """<p>A list of the top 20 shares with the highest capacity utilization, ordered by usage amount.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FairshareUtilizationDetail:
    out: FairshareUtilizationDetail = {}  # type: ignore[typeddict-item]
    if data.get("activeShareCount") is not None:
        out["active_share_count"] = data["activeShareCount"]
    if data.get("topCapacityUtilization") is not None:
        import capo_batch.types.fairshare_capacity_utilization_list

        out["top_capacity_utilization"] = (
            capo_batch.types.fairshare_capacity_utilization_list._deserialize_json(
                data["topCapacityUtilization"]
            )
        )
    return out
