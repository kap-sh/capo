"""Generated from Smithy prelude shape ``smithy.api#Blob``."""

import base64


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> bytes:
    return base64.b64decode(data)
