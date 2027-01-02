"""Generated from Smithy shape ``com.amazonaws.devicefarm#InstanceLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.string

InstanceLabels: TypeAlias = list["capo_device_farm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceLabels) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> InstanceLabels:
    return [item for item in data if item is not None]
