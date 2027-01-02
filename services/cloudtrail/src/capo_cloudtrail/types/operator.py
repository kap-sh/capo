"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Operator``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.operator_value

Operator: TypeAlias = list["capo_cloudtrail.types.operator_value.OperatorValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Operator) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Operator:
    return [item for item in data if item is not None]
