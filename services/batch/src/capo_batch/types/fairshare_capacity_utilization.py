"""Generated from Smithy shape ``com.amazonaws.batch#FairshareCapacityUtilization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.fairshare_capacity_usage_list
    import capo_batch.types.string


class FairshareCapacityUtilization(TypedDict, closed=True):
    share_identifier: NotRequired["capo_batch.types.string.String"]
    """<p>The share identifier for the fairshare scheduling job queue.</p>"""
    capacity_usage: NotRequired[
        "capo_batch.types.fairshare_capacity_usage_list.FairshareCapacityUsageList"
    ]
    """<p>The capacity usage information for this share, including the unit of measure and quantity being used. This is <code>VCPU</code> for Amazon EC2 and <code>cpu</code> for Amazon EKS.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FairshareCapacityUtilization:
    out: FairshareCapacityUtilization = {}  # type: ignore[typeddict-item]
    if data.get("shareIdentifier") is not None:
        out["share_identifier"] = data["shareIdentifier"]
    if data.get("capacityUsage") is not None:
        import capo_batch.types.fairshare_capacity_usage_list

        out["capacity_usage"] = (
            capo_batch.types.fairshare_capacity_usage_list._deserialize_json(
                data["capacityUsage"]
            )
        )
    return out
