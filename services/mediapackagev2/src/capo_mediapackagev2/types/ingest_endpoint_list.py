"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#IngestEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.ingest_endpoint

IngestEndpointList: TypeAlias = list[
    "capo_mediapackagev2.types.ingest_endpoint.IngestEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestEndpointList:
    import capo_mediapackagev2.types.ingest_endpoint

    out: IngestEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackagev2.types.ingest_endpoint._deserialize_json(item))
    return out
