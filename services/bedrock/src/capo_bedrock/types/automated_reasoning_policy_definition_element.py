"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyDefinitionElement``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_rule
    import capo_bedrock.types.automated_reasoning_policy_definition_type
    import capo_bedrock.types.automated_reasoning_policy_definition_variable


class AutomatedReasoningPolicyDefinitionElementPolicyDefinitionVariableMember(
    TypedDict, closed=True
):
    policyDefinitionVariable: "capo_bedrock.types.automated_reasoning_policy_definition_variable.AutomatedReasoningPolicyDefinitionVariable"


class AutomatedReasoningPolicyDefinitionElementPolicyDefinitionTypeMember(
    TypedDict, closed=True
):
    policyDefinitionType: "capo_bedrock.types.automated_reasoning_policy_definition_type.AutomatedReasoningPolicyDefinitionType"


class AutomatedReasoningPolicyDefinitionElementPolicyDefinitionRuleMember(
    TypedDict, closed=True
):
    policyDefinitionRule: "capo_bedrock.types.automated_reasoning_policy_definition_rule.AutomatedReasoningPolicyDefinitionRule"


AutomatedReasoningPolicyDefinitionElement: TypeAlias = (
    AutomatedReasoningPolicyDefinitionElementPolicyDefinitionVariableMember
    | AutomatedReasoningPolicyDefinitionElementPolicyDefinitionTypeMember
    | AutomatedReasoningPolicyDefinitionElementPolicyDefinitionRuleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningPolicyDefinitionElement:
    if data.get("policyDefinitionVariable") is not None:
        import capo_bedrock.types.automated_reasoning_policy_definition_variable

        return {
            "policyDefinitionVariable": capo_bedrock.types.automated_reasoning_policy_definition_variable._deserialize_json(
                data["policyDefinitionVariable"]
            )
        }
    elif data.get("policyDefinitionType") is not None:
        import capo_bedrock.types.automated_reasoning_policy_definition_type

        return {
            "policyDefinitionType": capo_bedrock.types.automated_reasoning_policy_definition_type._deserialize_json(
                data["policyDefinitionType"]
            )
        }
    elif data.get("policyDefinitionRule") is not None:
        import capo_bedrock.types.automated_reasoning_policy_definition_rule

        return {
            "policyDefinitionRule": capo_bedrock.types.automated_reasoning_policy_definition_rule._deserialize_json(
                data["policyDefinitionRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AutomatedReasoningPolicyDefinitionElement: no recognized variant key"
        )


def _redact_sensitive(
    value: AutomatedReasoningPolicyDefinitionElement,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policyDefinitionVariable" in value:
        import capo_bedrock.types.automated_reasoning_policy_definition_variable

        out["policyDefinitionVariable"] = (
            capo_bedrock.types.automated_reasoning_policy_definition_variable._redact_sensitive(
                value["policyDefinitionVariable"]
            )
        )
    if "policyDefinitionType" in value:
        import capo_bedrock.types.automated_reasoning_policy_definition_type

        out["policyDefinitionType"] = (
            capo_bedrock.types.automated_reasoning_policy_definition_type._redact_sensitive(
                value["policyDefinitionType"]
            )
        )
    if "policyDefinitionRule" in value:
        import capo_bedrock.types.automated_reasoning_policy_definition_rule

        out["policyDefinitionRule"] = (
            capo_bedrock.types.automated_reasoning_policy_definition_rule._redact_sensitive(
                value["policyDefinitionRule"]
            )
        )
    return out
