"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PolicyType``."""

from typing import Literal, TypeAlias, cast

PolicyType: TypeAlias = Literal[
    "DATA_PROTECTION_POLICY",
    "SUBSCRIPTION_FILTER_POLICY",
    "FIELD_INDEX_POLICY",
    "TRANSFORMER_POLICY",
    "METRIC_EXTRACTION_POLICY",
    "RETENTION_POLICY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PolicyType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PolicyType:
    return cast(PolicyType, data)
