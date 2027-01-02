"""Generated from Smithy shape ``com.amazonaws.sagemaker#NcclMetricLevel``."""

from typing import Literal, TypeAlias, cast

NcclMetricLevel: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NcclMetricLevel) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> NcclMetricLevel:
    return cast(NcclMetricLevel, data)
