"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaTemplateBodyExampleParams``."""

from typing import TypeAlias

MetaTemplateBodyExampleParams: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetaTemplateBodyExampleParams:
    return [item for item in data if item is not None]
