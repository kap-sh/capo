"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ThrottlingReason``."""

from typing import Literal, TypeAlias, cast

"""The sources of throttling."""
ThrottlingReason: TypeAlias = Literal[
    "THROTTLED_BY_RUNTIME",
    "THROTTLED_BY_REMOTE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ThrottlingReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ThrottlingReason:
    return cast(ThrottlingReason, data)
