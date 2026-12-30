"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfDescribeNetworkSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.describe_network_summary

__listOfDescribeNetworkSummary: TypeAlias = list[
    "capo_medialive.types.describe_network_summary.DescribeNetworkSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfDescribeNetworkSummary:
    import capo_medialive.types.describe_network_summary

    out: __listOfDescribeNetworkSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.describe_network_summary.deserialize_json(item))
    return out
