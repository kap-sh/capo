"""Generated from Smithy shape ``com.amazonaws.apiportal#FineGrainedAccessControl``."""

from typing import Literal, TypeAlias, cast

FineGrainedAccessControl: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FineGrainedAccessControl) -> str:
    return value


def _deserialize_json(data: str) -> FineGrainedAccessControl:
    return cast(FineGrainedAccessControl, data)
