"""Generated from Smithy shape ``com.amazonaws.acm#UsageTargetResourceType``."""

from typing import Literal, TypeAlias, cast

"""The type of a usage target that has no ARN. Values can be added; clients must accept values they do not know."""
UsageTargetResourceType: TypeAlias = Literal[
    "HOST",
    "EKS_POD",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UsageTargetResourceType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> UsageTargetResourceType:
    return cast(UsageTargetResourceType, data)
