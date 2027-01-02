"""Generated from Smithy shape ``com.amazonaws.securityagent#SecurityRequirementDocumentContent``."""

import base64
from typing import TypeAlias

SecurityRequirementDocumentContent: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityRequirementDocumentContent) -> str:
    return base64.b64encode(value).decode("ascii")
