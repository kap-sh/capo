"""Generated from Smithy shape ``com.amazonaws.codecommit#blob``."""

import base64
from typing import TypeAlias

blob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> blob:
    return base64.b64decode(data)
