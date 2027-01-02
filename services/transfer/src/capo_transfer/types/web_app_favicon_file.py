"""Generated from Smithy shape ``com.amazonaws.transfer#WebAppFaviconFile``."""

import base64
from typing import TypeAlias

WebAppFaviconFile: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebAppFaviconFile) -> str:
    return base64.b64encode(value).decode("ascii")


def _deserialize_aws_json_1_1(data: str) -> WebAppFaviconFile:
    return base64.b64decode(data)
