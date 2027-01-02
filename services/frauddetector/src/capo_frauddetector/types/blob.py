"""Generated from Smithy shape ``com.amazonaws.frauddetector#blob``."""

import base64
from typing import TypeAlias

blob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: blob) -> str:
    return base64.b64encode(value).decode("ascii")
