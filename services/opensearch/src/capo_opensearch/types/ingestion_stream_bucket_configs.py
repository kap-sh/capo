"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamBucketConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_bucket_config

IngestionStreamBucketConfigs: TypeAlias = list[
    "capo_opensearch.types.ingestion_stream_bucket_config.IngestionStreamBucketConfig"
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionStreamBucketConfigs) -> list:
    import capo_opensearch.types.ingestion_stream_bucket_config

    out: list = []
    for item in value:
        out.append(
            capo_opensearch.types.ingestion_stream_bucket_config.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> IngestionStreamBucketConfigs:
    import capo_opensearch.types.ingestion_stream_bucket_config

    out: IngestionStreamBucketConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.ingestion_stream_bucket_config.deserialize_json(item)
        )
    return out
