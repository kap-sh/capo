"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyDefinitionTypeValueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_type_value

AutomatedReasoningPolicyDefinitionTypeValueList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_definition_type_value.AutomatedReasoningPolicyDefinitionTypeValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutomatedReasoningPolicyDefinitionTypeValueList) -> list:
    import capo_bedrock.types.automated_reasoning_policy_definition_type_value

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.automated_reasoning_policy_definition_type_value._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AutomatedReasoningPolicyDefinitionTypeValueList:
    import capo_bedrock.types.automated_reasoning_policy_definition_type_value

    out: AutomatedReasoningPolicyDefinitionTypeValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_definition_type_value._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: AutomatedReasoningPolicyDefinitionTypeValueList,
) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_definition_type_value

    return [
        capo_bedrock.types.automated_reasoning_policy_definition_type_value._redact_sensitive(
            item
        )
        for item in value
    ]
