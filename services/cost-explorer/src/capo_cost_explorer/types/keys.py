"""Generated from Smithy shape ``com.amazonaws.costexplorer#Keys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.key

Keys: TypeAlias = list["capo_cost_explorer.types.key.Key"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Keys:
    return [item for item in data if item is not None]
