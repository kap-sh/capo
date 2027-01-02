"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#StreamingAccessDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.streaming_access_details

StreamingAccessDetailsList: TypeAlias = list[
    "capo_resource_explorer_2.types.streaming_access_details.StreamingAccessDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamingAccessDetailsList:
    import capo_resource_explorer_2.types.streaming_access_details

    out: StreamingAccessDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_explorer_2.types.streaming_access_details._deserialize_json(
                item
            )
        )
    return out
