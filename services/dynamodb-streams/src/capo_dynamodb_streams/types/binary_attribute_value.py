"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#BinaryAttributeValue``."""

import base64
from typing import TypeAlias

BinaryAttributeValue: TypeAlias = bytes


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BinaryAttributeValue:
    return base64.b64decode(data)
