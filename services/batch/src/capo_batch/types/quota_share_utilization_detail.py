"""Generated from Smithy shape ``com.amazonaws.batch#QuotaShareUtilizationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_utilization_list


class QuotaShareUtilizationDetail(TypedDict, closed=True):
    top_capacity_utilization: NotRequired[
        "capo_batch.types.quota_share_capacity_utilization_list.QuotaShareCapacityUtilizationList"
    ]
    """<p>A list of the top capacity utilizations across quota shares associated with a job queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuotaShareUtilizationDetail:
    out: QuotaShareUtilizationDetail = {}  # type: ignore[typeddict-item]
    if data.get("topCapacityUtilization") is not None:
        import capo_batch.types.quota_share_capacity_utilization_list

        out["top_capacity_utilization"] = (
            capo_batch.types.quota_share_capacity_utilization_list._deserialize_json(
                data["topCapacityUtilization"]
            )
        )
    return out
