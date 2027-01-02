"""Generated from Smithy shape ``com.amazonaws.ssm#CloudProvider``."""

from typing import Literal, TypeAlias, cast

CloudProvider: TypeAlias = Literal[
    "AWS",
    "Azure",
    "GCP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudProvider) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CloudProvider:
    return cast(CloudProvider, data)
