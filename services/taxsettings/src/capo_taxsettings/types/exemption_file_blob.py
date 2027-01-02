"""Generated from Smithy shape ``com.amazonaws.taxsettings#ExemptionFileBlob``."""

import base64
from typing import TypeAlias

ExemptionFileBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: ExemptionFileBlob) -> str:
    return base64.b64encode(value).decode("ascii")
