"""Generated from Smithy shape ``com.amazonaws.wafv2#ActionValue``."""

from typing import Literal, TypeAlias, cast

ActionValue: TypeAlias = Literal[
    "ALLOW",
    "BLOCK",
    "COUNT",
    "CAPTCHA",
    "CHALLENGE",
    "MONETIZE",
    "EXCLUDED_AS_COUNT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActionValue) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ActionValue:
    return cast(ActionValue, data)
