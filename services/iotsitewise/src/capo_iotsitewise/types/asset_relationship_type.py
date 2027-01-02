"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetRelationshipType``."""

from typing import Literal, TypeAlias, cast

AssetRelationshipType: TypeAlias = Literal["HIERARCHY",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AssetRelationshipType:
    return cast(AssetRelationshipType, data)
