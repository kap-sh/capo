"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailTopicType``."""

from typing import Literal, TypeAlias, cast

GuardrailTopicType: TypeAlias = Literal["DENY",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> GuardrailTopicType:
    return cast(GuardrailTopicType, data)
