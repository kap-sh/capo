"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ShareResourceType``."""

from typing import Literal, TypeAlias, cast

ShareResourceType: TypeAlias = Literal[
    "WORKLOAD",
    "LENS",
    "PROFILE",
    "TEMPLATE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ShareResourceType) -> str:
    return value


def _deserialize_json(data: str) -> ShareResourceType:
    return cast(ShareResourceType, data)
