"""Generated from Smithy shape ``com.amazonaws.sagemaker#HostMetricLevel``."""

from typing import Literal, TypeAlias, cast

HostMetricLevel: TypeAlias = Literal[
    "DISABLED",
    "BASIC",
    "ADVANCED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HostMetricLevel) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> HostMetricLevel:
    return cast(HostMetricLevel, data)
