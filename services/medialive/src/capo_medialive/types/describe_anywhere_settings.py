"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeAnywhereSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeAnywhereSettings(TypedDict, closed=True):
    channel_placement_group_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the channel placement group for the channel."""
    cluster_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the cluster for the channel."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAnywhereSettings:
    out: DescribeAnywhereSettings = {}  # type: ignore[typeddict-item]
    if data.get("channelPlacementGroupId") is not None:
        out["channel_placement_group_id"] = data["channelPlacementGroupId"]
    if data.get("clusterId") is not None:
        out["cluster_id"] = data["clusterId"]
    return out
