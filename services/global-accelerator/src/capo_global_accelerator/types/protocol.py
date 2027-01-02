"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Protocol``."""

from typing import Literal, TypeAlias, cast

Protocol: TypeAlias = Literal[
    "TCP",
    "UDP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Protocol) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> Protocol:
    return cast(Protocol, data)
