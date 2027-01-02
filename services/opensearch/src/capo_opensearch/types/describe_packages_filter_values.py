"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribePackagesFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.describe_packages_filter_value

DescribePackagesFilterValues: TypeAlias = list[
    "capo_opensearch.types.describe_packages_filter_value.DescribePackagesFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribePackagesFilterValues) -> list:
    return list(value)
