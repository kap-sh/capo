"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupAssociationType``."""

from typing import Literal, TypeAlias, cast

PackageGroupAssociationType: TypeAlias = Literal[
    "STRONG",
    "WEAK",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PackageGroupAssociationType:
    return cast(PackageGroupAssociationType, data)
