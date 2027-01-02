"""Generated from Smithy shape ``com.amazonaws.acm#PrevalidationType``."""

from typing import Literal, TypeAlias, cast

PrevalidationType: TypeAlias = Literal[
    "DNS_PREVALIDATION",
    "DNS",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> PrevalidationType:
    return cast(PrevalidationType, data)
