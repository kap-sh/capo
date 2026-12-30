"""Generated from Smithy shape ``com.amazonaws.dynamodb#ContributorInsightsAction``."""

from typing import Literal, TypeAlias

ContributorInsightsAction: TypeAlias = Literal[
    "ENABLE",
    "DISABLE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ContributorInsightsAction) -> str:
    return value
