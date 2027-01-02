"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribePackagesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.describe_packages_filter

DescribePackagesFilterList: TypeAlias = list[
    "capo_opensearch.types.describe_packages_filter.DescribePackagesFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribePackagesFilterList) -> list:
    import capo_opensearch.types.describe_packages_filter

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.describe_packages_filter._serialize_json(item))
    return out
