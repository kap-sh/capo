"""Generated from Smithy shape ``com.amazonaws.evs#ConnectorType``."""

from typing import Literal, TypeAlias, cast

ConnectorType: TypeAlias = Literal[
    "OPERATIONS_MANAGER",
    "SDDC_MANAGER",
    "VCENTER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConnectorType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ConnectorType:
    return cast(ConnectorType, data)
