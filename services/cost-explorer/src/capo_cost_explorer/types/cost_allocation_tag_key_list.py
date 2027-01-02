"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostAllocationTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.tag_key

CostAllocationTagKeyList: TypeAlias = list["capo_cost_explorer.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CostAllocationTagKeyList) -> list:
    return list(value)
