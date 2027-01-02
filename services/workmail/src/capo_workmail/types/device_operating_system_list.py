"""Generated from Smithy shape ``com.amazonaws.workmail#DeviceOperatingSystemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.device_operating_system

DeviceOperatingSystemList: TypeAlias = list[
    "capo_workmail.types.device_operating_system.DeviceOperatingSystem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceOperatingSystemList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DeviceOperatingSystemList:
    return [item for item in data if item is not None]
