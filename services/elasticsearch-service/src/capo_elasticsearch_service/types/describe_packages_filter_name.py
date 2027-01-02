"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribePackagesFilterName``."""

from typing import Literal, TypeAlias

DescribePackagesFilterName: TypeAlias = Literal[
    "PackageID",
    "PackageName",
    "PackageStatus",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribePackagesFilterName) -> str:
    return value
