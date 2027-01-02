"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageVersionSortType``."""

from typing import Literal, TypeAlias

PackageVersionSortType: TypeAlias = Literal["PUBLISHED_TIME",]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageVersionSortType) -> str:
    return value
