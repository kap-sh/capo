"""Generated from Smithy shape ``com.amazonaws.invoicing#Protocol``."""

from typing import Literal, TypeAlias, cast

Protocol: TypeAlias = Literal[
    "CXML",
    "UBL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Protocol) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> Protocol:
    return cast(Protocol, data)
