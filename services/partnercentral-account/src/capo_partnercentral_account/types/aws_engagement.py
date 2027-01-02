"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AwsEngagement``."""

from typing import Literal, TypeAlias, cast

AwsEngagement: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AwsEngagement) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AwsEngagement:
    return cast(AwsEngagement, data)
