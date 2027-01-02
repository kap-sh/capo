"""Generated from Smithy shape ``com.amazonaws.connect#DescribeTrafficDistributionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.traffic_distribution_group


class DescribeTrafficDistributionGroupResponse(TypedDict, closed=True):
    traffic_distribution_group: NotRequired[
        "capo_connect.types.traffic_distribution_group.TrafficDistributionGroup"
    ]
    """<p>Information about the traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTrafficDistributionGroupResponse:
    out: DescribeTrafficDistributionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrafficDistributionGroup") is not None:
        import capo_connect.types.traffic_distribution_group

        out["traffic_distribution_group"] = (
            capo_connect.types.traffic_distribution_group._deserialize_json(
                data["TrafficDistributionGroup"]
            )
        )
    return out
