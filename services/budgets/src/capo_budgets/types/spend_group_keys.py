"""Generated from Smithy shape ``com.amazonaws.budgets#SpendGroupKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.spend_group_key

SpendGroupKeys: TypeAlias = list["capo_budgets.types.spend_group_key.SpendGroupKey"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendGroupKeys) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> SpendGroupKeys:
    return [item for item in data if item is not None]
