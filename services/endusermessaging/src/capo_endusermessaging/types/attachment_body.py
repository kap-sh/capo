"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AttachmentBody``."""

import base64
from typing import TypeAlias

"""<p>The content of an attachment, up to 5 MiB.</p>"""
AttachmentBody: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: AttachmentBody) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> AttachmentBody:
    return base64.b64decode(data)
