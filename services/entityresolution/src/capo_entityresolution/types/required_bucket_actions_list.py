"""Generated from Smithy shape ``com.amazonaws.entityresolution#RequiredBucketActionsList``."""

from typing import TypeAlias

RequiredBucketActionsList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RequiredBucketActionsList:
    return [item for item in data if item is not None]
