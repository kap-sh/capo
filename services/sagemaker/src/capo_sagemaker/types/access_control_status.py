"""Generated from Smithy shape ``com.amazonaws.sagemaker#AccessControlStatus``."""

from typing import Literal, TypeAlias, cast

AccessControlStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccessControlStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AccessControlStatus:
    return cast(AccessControlStatus, data)
