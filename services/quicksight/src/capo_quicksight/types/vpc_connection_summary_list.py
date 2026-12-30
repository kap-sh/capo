"""Generated from Smithy shape ``com.amazonaws.quicksight#VPCConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.vpc_connection_summary

VPCConnectionSummaryList: TypeAlias = list[
    "capo_quicksight.types.vpc_connection_summary.VPCConnectionSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> VPCConnectionSummaryList:
    import capo_quicksight.types.vpc_connection_summary

    out: VPCConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.vpc_connection_summary.deserialize_json(item))
    return out
