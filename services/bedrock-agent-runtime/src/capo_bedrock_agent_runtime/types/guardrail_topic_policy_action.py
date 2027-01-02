"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailTopicPolicyAction``."""

from typing import Literal, TypeAlias, cast

GuardrailTopicPolicyAction: TypeAlias = Literal["BLOCKED",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailTopicPolicyAction:
    return cast(GuardrailTopicPolicyAction, data)
