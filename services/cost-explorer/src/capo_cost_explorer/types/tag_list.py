"""Generated from Smithy shape ``com.amazonaws.costexplorer#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.entity

TagList: TypeAlias = list["capo_cost_explorer.types.entity.Entity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TagList:
    return [item for item in data if item is not None]
