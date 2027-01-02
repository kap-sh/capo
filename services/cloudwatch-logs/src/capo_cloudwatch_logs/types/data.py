"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Data``."""

import base64
from typing import TypeAlias

Data: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Data:
    return base64.b64decode(data)
