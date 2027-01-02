"""Generated from Smithy shape ``com.amazonaws.fsx#Aggregates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.aggregate

Aggregates: TypeAlias = list["capo_fsx.types.aggregate.Aggregate"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Aggregates) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Aggregates:
    return [item for item in data if item is not None]
