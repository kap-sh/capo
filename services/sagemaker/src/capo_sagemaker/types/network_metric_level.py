"""Generated from Smithy shape ``com.amazonaws.sagemaker#NetworkMetricLevel``."""

from typing import Literal, TypeAlias, cast

NetworkMetricLevel: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkMetricLevel) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> NetworkMetricLevel:
    return cast(NetworkMetricLevel, data)
