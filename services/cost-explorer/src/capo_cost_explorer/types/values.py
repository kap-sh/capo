"""Generated from Smithy shape ``com.amazonaws.costexplorer#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.value

Values: TypeAlias = list["capo_cost_explorer.types.value.Value"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Values) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Values:
    return [item for item in data if item is not None]
