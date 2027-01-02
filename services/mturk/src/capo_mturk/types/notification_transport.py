"""Generated from Smithy shape ``com.amazonaws.mturk#NotificationTransport``."""

from typing import Literal, TypeAlias

NotificationTransport: TypeAlias = Literal[
    "Email",
    "SQS",
    "SNS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationTransport) -> str:
    return value
