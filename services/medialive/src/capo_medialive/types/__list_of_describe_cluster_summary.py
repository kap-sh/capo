"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfDescribeClusterSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.describe_cluster_summary

__listOfDescribeClusterSummary: TypeAlias = list[
    "capo_medialive.types.describe_cluster_summary.DescribeClusterSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDescribeClusterSummary:
    import capo_medialive.types.describe_cluster_summary

    out: __listOfDescribeClusterSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.describe_cluster_summary._deserialize_json(item)
        )
    return out
