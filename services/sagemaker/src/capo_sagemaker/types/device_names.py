"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeviceNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.device_name

DeviceNames: TypeAlias = list["capo_sagemaker.types.device_name.DeviceName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceNames) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DeviceNames:
    return [item for item in data if item is not None]
