"""Generated from Smithy shape ``com.amazonaws.chatbot#GuardrailPolicyArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.guardrail_policy_arn

GuardrailPolicyArnList: TypeAlias = list[
    "capo_chatbot.types.guardrail_policy_arn.GuardrailPolicyArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailPolicyArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> GuardrailPolicyArnList:
    return [item for item in data if item is not None]
