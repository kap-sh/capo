"""Generated from Smithy prelude shape ``smithy.api#Blob``."""

import base64


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> bytes:
    return base64.b64decode(data)
