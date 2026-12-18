"""Generated from Smithy shape ``com.amazonaws.connect#DeleteTrafficDistributionGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.traffic_distribution_group_id_or_arn


class DeleteTrafficDistributionGroupRequest(TypedDict, closed=True):
    traffic_distribution_group_id: "capo_connect.types.traffic_distribution_group_id_or_arn.TrafficDistributionGroupIdOrArn"
    """<p>The identifier of the traffic distribution group. This can be the ID or the ARN of the traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTrafficDistributionGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteTrafficDistributionGroupRequest:
    out: DeleteTrafficDistributionGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("TrafficDistributionGroupId") is not None:
        out["traffic_distribution_group_id"] = data["TrafficDistributionGroupId"]
    else:
        out["traffic_distribution_group_id"] = ""
    return out
