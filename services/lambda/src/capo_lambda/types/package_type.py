"""Generated from Smithy shape ``com.amazonaws.lambda#PackageType``."""

from typing import Literal, TypeAlias, cast

PackageType: TypeAlias = Literal[
    "Zip",
    "Image",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageType) -> str:
    return value


def _deserialize_json(data: str) -> PackageType:
    return cast(PackageType, data)
