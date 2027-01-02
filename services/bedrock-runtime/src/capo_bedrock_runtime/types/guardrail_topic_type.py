"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailTopicType``."""

from typing import Literal, TypeAlias, cast

GuardrailTopicType: TypeAlias = Literal["DENY",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailTopicType:
    return cast(GuardrailTopicType, data)
