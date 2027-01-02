"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceType``."""

from typing import Literal, TypeAlias, cast

DeviceType: TypeAlias = Literal[
    "PHYSICAL",
    "VIRTUAL",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DeviceType:
    return cast(DeviceType, data)
