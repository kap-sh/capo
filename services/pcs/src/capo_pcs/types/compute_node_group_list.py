"""Generated from Smithy shape ``com.amazonaws.pcs#ComputeNodeGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.compute_node_group_summary

ComputeNodeGroupList: TypeAlias = list[
    "capo_pcs.types.compute_node_group_summary.ComputeNodeGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ComputeNodeGroupList:
    import capo_pcs.types.compute_node_group_summary

    out: ComputeNodeGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pcs.types.compute_node_group_summary._deserialize_aws_json_1_0(item)
        )
    return out
