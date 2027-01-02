"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BatchGetDestinationEndpointErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.batch_get_destination_endpoint_error

BatchGetDestinationEndpointErrorList: TypeAlias = list[
    "capo_mediaconnect.types.batch_get_destination_endpoint_error.BatchGetDestinationEndpointError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetDestinationEndpointErrorList:
    import capo_mediaconnect.types.batch_get_destination_endpoint_error

    out: BatchGetDestinationEndpointErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.batch_get_destination_endpoint_error._deserialize_json(
                item
            )
        )
    return out
