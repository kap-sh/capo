"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BatchGetSourceEndpointErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.batch_get_source_endpoint_error

BatchGetSourceEndpointErrorList: TypeAlias = list[
    "capo_mediaconnect.types.batch_get_source_endpoint_error.BatchGetSourceEndpointError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetSourceEndpointErrorList:
    import capo_mediaconnect.types.batch_get_source_endpoint_error

    out: BatchGetSourceEndpointErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.batch_get_source_endpoint_error._deserialize_json(
                item
            )
        )
    return out
