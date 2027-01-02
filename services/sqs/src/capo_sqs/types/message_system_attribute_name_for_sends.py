"""Generated from Smithy shape ``com.amazonaws.sqs#MessageSystemAttributeNameForSends``."""

from typing import Literal, TypeAlias

MessageSystemAttributeNameForSends: TypeAlias = Literal["AWSTraceHeader",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MessageSystemAttributeNameForSends) -> str:
    return value
