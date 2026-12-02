"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceType``."""

from typing import Literal, TypeAlias, cast

DeviceType: TypeAlias = Literal[
    "PHYSICAL",
    "VIRTUAL",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeviceType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> DeviceType:
    return cast(DeviceType, data)
