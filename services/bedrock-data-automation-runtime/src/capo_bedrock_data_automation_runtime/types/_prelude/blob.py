"""Generated from Smithy prelude shape ``smithy.api#Blob``."""

import base64


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: bytes) -> str:
    return base64.b64encode(value).decode("ascii")
