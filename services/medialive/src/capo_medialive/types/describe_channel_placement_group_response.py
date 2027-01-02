"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeChannelPlacementGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.channel_placement_group_state


class DescribeChannelPlacementGroupResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of this ChannelPlacementGroup. It is automatically assigned when the ChannelPlacementGroup is created."""
    channels: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """Used in ListChannelPlacementGroupsResult"""
    cluster_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the Cluster that the Node belongs to."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the ChannelPlacementGroup. Unique in the AWS account. The ID is the resource-id portion of the ARN."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The name that you specified for the ChannelPlacementGroup."""
    nodes: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """An array with one item, which is the single Node that is associated with the ChannelPlacementGroup."""
    state: NotRequired[
        "capo_medialive.types.channel_placement_group_state.ChannelPlacementGroupState"
    ]
    """The current state of the ChannelPlacementGroup."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeChannelPlacementGroupResponse:
    out: DescribeChannelPlacementGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("channels") is not None:
        import capo_medialive.types.__list_of__string

        out["channels"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["channels"]
        )
    if data.get("clusterId") is not None:
        out["cluster_id"] = data["clusterId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("nodes") is not None:
        import capo_medialive.types.__list_of__string

        out["nodes"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["nodes"]
        )
    if data.get("state") is not None:
        import capo_medialive.types.channel_placement_group_state

        out["state"] = (
            capo_medialive.types.channel_placement_group_state._deserialize_json(
                data["state"]
            )
        )
    return out
