"""Generated from Smithy shape ``com.amazonaws.redshiftdata#Blob``."""

import base64
from typing import TypeAlias

Blob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Blob:
    return base64.b64decode(data)
