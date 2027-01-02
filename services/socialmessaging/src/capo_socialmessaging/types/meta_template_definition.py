"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaTemplateDefinition``."""

import base64
from typing import TypeAlias

MetaTemplateDefinition: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: MetaTemplateDefinition) -> str:
    return base64.b64encode(value).decode("ascii")
