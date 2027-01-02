"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ResourceEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_endpoint_list_item

ResourceEndpointList: TypeAlias = list[
    "capo_kinesis_video.types.resource_endpoint_list_item.ResourceEndpointListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceEndpointList:
    import capo_kinesis_video.types.resource_endpoint_list_item

    out: ResourceEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video.types.resource_endpoint_list_item._deserialize_json(item)
        )
    return out
