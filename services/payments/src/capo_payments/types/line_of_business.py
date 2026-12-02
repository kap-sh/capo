"""Generated from Smithy shape ``com.amazonaws.payments#LineOfBusiness``."""

from typing import Literal, TypeAlias, cast

LineOfBusiness: TypeAlias = Literal[
    "AWS_CLOUD_SERVICES",
    "PROSERVE_MARKETING_AND_TRAINING",
    "AWS_MARKETPLACE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: LineOfBusiness) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> LineOfBusiness:
    return cast(LineOfBusiness, data)
