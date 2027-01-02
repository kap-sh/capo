"""Generated from Smithy shape ``com.amazonaws.medialive#ListChannelPlacementGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_describe_channel_placement_group_summary
    import capo_medialive.types.__string


class ListChannelPlacementGroupsResponse(TypedDict, closed=True):
    channel_placement_groups: NotRequired[
        "capo_medialive.types.__list_of_describe_channel_placement_group_summary.__listOfDescribeChannelPlacementGroupSummary"
    ]
    """An array of ChannelPlacementGroups that exist in the Cluster."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token for the next result."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChannelPlacementGroupsResponse:
    out: ListChannelPlacementGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelPlacementGroups") is not None:
        import capo_medialive.types.__list_of_describe_channel_placement_group_summary

        out["channel_placement_groups"] = (
            capo_medialive.types.__list_of_describe_channel_placement_group_summary._deserialize_json(
                data["channelPlacementGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
