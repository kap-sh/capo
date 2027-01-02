"""Generated from Smithy shape ``com.amazonaws.devicefarm#IosPaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.string

IosPaths: TypeAlias = list["capo_device_farm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IosPaths) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> IosPaths:
    return [item for item in data if item is not None]
