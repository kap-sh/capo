"""Generated from Smithy shape ``com.amazonaws.lambda#InstanceTypeSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.instance_type

InstanceTypeSet: TypeAlias = list["capo_lambda.types.instance_type.InstanceType"]


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceTypeSet) -> list:
    return list(value)


def _deserialize_json(data: list) -> InstanceTypeSet:
    return [item for item in data if item is not None]
