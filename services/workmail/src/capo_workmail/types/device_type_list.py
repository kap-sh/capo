"""Generated from Smithy shape ``com.amazonaws.workmail#DeviceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.device_type

DeviceTypeList: TypeAlias = list["capo_workmail.types.device_type.DeviceType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceTypeList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DeviceTypeList:
    return [item for item in data if item is not None]
