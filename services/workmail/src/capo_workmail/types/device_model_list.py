"""Generated from Smithy shape ``com.amazonaws.workmail#DeviceModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.device_model

DeviceModelList: TypeAlias = list["capo_workmail.types.device_model.DeviceModel"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceModelList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DeviceModelList:
    return [item for item in data if item is not None]
