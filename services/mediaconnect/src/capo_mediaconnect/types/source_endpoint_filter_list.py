"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.source_endpoint_filter

SourceEndpointFilterList: TypeAlias = list[
    "capo_mediaconnect.types.source_endpoint_filter.SourceEndpointFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceEndpointFilterList) -> list:
    import capo_mediaconnect.types.source_endpoint_filter

    out: list = []
    for item in value:
        out.append(capo_mediaconnect.types.source_endpoint_filter._serialize_json(item))
    return out
