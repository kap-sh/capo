"""Generated from Smithy shape ``com.amazonaws.evs#InstanceType``."""

from typing import Literal, TypeAlias, cast

InstanceType: TypeAlias = Literal[
    "i4i.metal",
    "i7i.metal-24xl",
    "i7i.metal-48xl",
    "r7i.metal-24xl",
    "r7i.metal-48xl",
    "i7ie.metal-24xl",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> InstanceType:
    return cast(InstanceType, data)
