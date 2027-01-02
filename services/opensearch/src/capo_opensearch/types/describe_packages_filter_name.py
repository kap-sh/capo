"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribePackagesFilterName``."""

from typing import Literal, TypeAlias

DescribePackagesFilterName: TypeAlias = Literal[
    "PackageID",
    "PackageName",
    "PackageStatus",
    "PackageType",
    "EngineVersion",
    "PackageOwner",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribePackagesFilterName) -> str:
    return value
