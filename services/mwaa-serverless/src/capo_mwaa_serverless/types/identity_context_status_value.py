"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#IdentityContextStatusValue``."""

from typing import Literal, TypeAlias, cast

IdentityContextStatusValue: TypeAlias = Literal[
    "ACTIVE",
    "EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> IdentityContextStatusValue:
    return cast(IdentityContextStatusValue, data)
