"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyRetentionPeriodType``."""

from typing import Literal, TypeAlias, cast

SnapshotPolicyRetentionPeriodType: TypeAlias = Literal[
    "SECONDS",
    "MINUTES",
    "HOURS",
    "DAYS",
    "MONTHS",
    "YEARS",
    "INFINITE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyRetentionPeriodType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SnapshotPolicyRetentionPeriodType:
    return cast(SnapshotPolicyRetentionPeriodType, data)
