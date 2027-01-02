"""Generated from Smithy shape ``com.amazonaws.connect#CreateTrafficDistributionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.acgr_traffic_distribution_group_arn
    import capo_connect.types.acgr_traffic_distribution_group_id


class CreateTrafficDistributionGroupResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_connect.types.acgr_traffic_distribution_group_id.ACGRTrafficDistributionGroupId"
    ]
    """<p>The identifier of the traffic distribution group. This can be the ID or the ARN of the traffic distribution group.</p>"""
    arn: NotRequired[
        "capo_connect.types.acgr_traffic_distribution_group_arn.ACGRTrafficDistributionGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTrafficDistributionGroupResponse:
    out: CreateTrafficDistributionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
