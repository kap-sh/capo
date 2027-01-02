"""Generated from Smithy shape ``com.amazonaws.s3vectors#NonFilterableMetadataKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.metadata_key

NonFilterableMetadataKeys: TypeAlias = list[
    "capo_s3vectors.types.metadata_key.MetadataKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NonFilterableMetadataKeys) -> list:
    return list(value)


def _deserialize_json(data: list) -> NonFilterableMetadataKeys:
    return [item for item in data if item is not None]
