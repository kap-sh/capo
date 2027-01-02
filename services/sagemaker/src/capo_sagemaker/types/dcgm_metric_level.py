"""Generated from Smithy shape ``com.amazonaws.sagemaker#DcgmMetricLevel``."""

from typing import Literal, TypeAlias, cast

DcgmMetricLevel: TypeAlias = Literal[
    "DISABLED",
    "BASIC",
    "ADVANCED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DcgmMetricLevel) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> DcgmMetricLevel:
    return cast(DcgmMetricLevel, data)
