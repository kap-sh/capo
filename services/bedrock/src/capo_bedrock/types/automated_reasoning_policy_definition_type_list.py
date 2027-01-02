"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyDefinitionTypeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_type

AutomatedReasoningPolicyDefinitionTypeList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_definition_type.AutomatedReasoningPolicyDefinitionType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutomatedReasoningPolicyDefinitionTypeList) -> list:
    import capo_bedrock.types.automated_reasoning_policy_definition_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.automated_reasoning_policy_definition_type._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AutomatedReasoningPolicyDefinitionTypeList:
    import capo_bedrock.types.automated_reasoning_policy_definition_type

    out: AutomatedReasoningPolicyDefinitionTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_definition_type._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AutomatedReasoningPolicyDefinitionTypeList) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_definition_type

    return [
        capo_bedrock.types.automated_reasoning_policy_definition_type._redact_sensitive(
            item
        )
        for item in value
    ]
