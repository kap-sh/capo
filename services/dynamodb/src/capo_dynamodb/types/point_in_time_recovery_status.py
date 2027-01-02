"""Generated from Smithy shape ``com.amazonaws.dynamodb#PointInTimeRecoveryStatus``."""

from typing import Literal, TypeAlias, cast

PointInTimeRecoveryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> PointInTimeRecoveryStatus:
    return cast(PointInTimeRecoveryStatus, data)
