"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeChannelPlacementGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeChannelPlacementGroupRequest(TypedDict, closed=True):
    channel_placement_group_id: "capo_medialive.types.__string.__string"
    """The ID of the channel placement group."""
    cluster_id: "capo_medialive.types.__string.__string"
    """The ID of the cluster."""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeChannelPlacementGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeChannelPlacementGroupRequest:
    out: DescribeChannelPlacementGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelPlacementGroupId") is not None:
        out["channel_placement_group_id"] = data["ChannelPlacementGroupId"]
    else:
        out["channel_placement_group_id"] = ""
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    else:
        out["cluster_id"] = ""
    return out
