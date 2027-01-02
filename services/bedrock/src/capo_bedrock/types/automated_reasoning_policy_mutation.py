"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyMutation``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_add_rule_mutation
    import capo_bedrock.types.automated_reasoning_policy_add_type_mutation
    import capo_bedrock.types.automated_reasoning_policy_add_variable_mutation
    import capo_bedrock.types.automated_reasoning_policy_delete_rule_mutation
    import capo_bedrock.types.automated_reasoning_policy_delete_type_mutation
    import capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation
    import capo_bedrock.types.automated_reasoning_policy_update_rule_mutation
    import capo_bedrock.types.automated_reasoning_policy_update_type_mutation
    import capo_bedrock.types.automated_reasoning_policy_update_variable_mutation


class AutomatedReasoningPolicyMutationAddTypeMember(TypedDict, closed=True):
    addType: "capo_bedrock.types.automated_reasoning_policy_add_type_mutation.AutomatedReasoningPolicyAddTypeMutation"


class AutomatedReasoningPolicyMutationUpdateTypeMember(TypedDict, closed=True):
    updateType: "capo_bedrock.types.automated_reasoning_policy_update_type_mutation.AutomatedReasoningPolicyUpdateTypeMutation"


class AutomatedReasoningPolicyMutationDeleteTypeMember(TypedDict, closed=True):
    deleteType: "capo_bedrock.types.automated_reasoning_policy_delete_type_mutation.AutomatedReasoningPolicyDeleteTypeMutation"


class AutomatedReasoningPolicyMutationAddVariableMember(TypedDict, closed=True):
    addVariable: "capo_bedrock.types.automated_reasoning_policy_add_variable_mutation.AutomatedReasoningPolicyAddVariableMutation"


class AutomatedReasoningPolicyMutationUpdateVariableMember(TypedDict, closed=True):
    updateVariable: "capo_bedrock.types.automated_reasoning_policy_update_variable_mutation.AutomatedReasoningPolicyUpdateVariableMutation"


class AutomatedReasoningPolicyMutationDeleteVariableMember(TypedDict, closed=True):
    deleteVariable: "capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation.AutomatedReasoningPolicyDeleteVariableMutation"


class AutomatedReasoningPolicyMutationAddRuleMember(TypedDict, closed=True):
    addRule: "capo_bedrock.types.automated_reasoning_policy_add_rule_mutation.AutomatedReasoningPolicyAddRuleMutation"


class AutomatedReasoningPolicyMutationUpdateRuleMember(TypedDict, closed=True):
    updateRule: "capo_bedrock.types.automated_reasoning_policy_update_rule_mutation.AutomatedReasoningPolicyUpdateRuleMutation"


class AutomatedReasoningPolicyMutationDeleteRuleMember(TypedDict, closed=True):
    deleteRule: "capo_bedrock.types.automated_reasoning_policy_delete_rule_mutation.AutomatedReasoningPolicyDeleteRuleMutation"


AutomatedReasoningPolicyMutation: TypeAlias = (
    AutomatedReasoningPolicyMutationAddTypeMember
    | AutomatedReasoningPolicyMutationUpdateTypeMember
    | AutomatedReasoningPolicyMutationDeleteTypeMember
    | AutomatedReasoningPolicyMutationAddVariableMember
    | AutomatedReasoningPolicyMutationUpdateVariableMember
    | AutomatedReasoningPolicyMutationDeleteVariableMember
    | AutomatedReasoningPolicyMutationAddRuleMember
    | AutomatedReasoningPolicyMutationUpdateRuleMember
    | AutomatedReasoningPolicyMutationDeleteRuleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningPolicyMutation:
    if data.get("addType") is not None:
        import capo_bedrock.types.automated_reasoning_policy_add_type_mutation

        return {
            "addType": capo_bedrock.types.automated_reasoning_policy_add_type_mutation._deserialize_json(
                data["addType"]
            )
        }
    elif data.get("updateType") is not None:
        import capo_bedrock.types.automated_reasoning_policy_update_type_mutation

        return {
            "updateType": capo_bedrock.types.automated_reasoning_policy_update_type_mutation._deserialize_json(
                data["updateType"]
            )
        }
    elif data.get("deleteType") is not None:
        import capo_bedrock.types.automated_reasoning_policy_delete_type_mutation

        return {
            "deleteType": capo_bedrock.types.automated_reasoning_policy_delete_type_mutation._deserialize_json(
                data["deleteType"]
            )
        }
    elif data.get("addVariable") is not None:
        import capo_bedrock.types.automated_reasoning_policy_add_variable_mutation

        return {
            "addVariable": capo_bedrock.types.automated_reasoning_policy_add_variable_mutation._deserialize_json(
                data["addVariable"]
            )
        }
    elif data.get("updateVariable") is not None:
        import capo_bedrock.types.automated_reasoning_policy_update_variable_mutation

        return {
            "updateVariable": capo_bedrock.types.automated_reasoning_policy_update_variable_mutation._deserialize_json(
                data["updateVariable"]
            )
        }
    elif data.get("deleteVariable") is not None:
        import capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation

        return {
            "deleteVariable": capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation._deserialize_json(
                data["deleteVariable"]
            )
        }
    elif data.get("addRule") is not None:
        import capo_bedrock.types.automated_reasoning_policy_add_rule_mutation

        return {
            "addRule": capo_bedrock.types.automated_reasoning_policy_add_rule_mutation._deserialize_json(
                data["addRule"]
            )
        }
    elif data.get("updateRule") is not None:
        import capo_bedrock.types.automated_reasoning_policy_update_rule_mutation

        return {
            "updateRule": capo_bedrock.types.automated_reasoning_policy_update_rule_mutation._deserialize_json(
                data["updateRule"]
            )
        }
    elif data.get("deleteRule") is not None:
        import capo_bedrock.types.automated_reasoning_policy_delete_rule_mutation

        return {
            "deleteRule": capo_bedrock.types.automated_reasoning_policy_delete_rule_mutation._deserialize_json(
                data["deleteRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AutomatedReasoningPolicyMutation: no recognized variant key"
        )


def _redact_sensitive(value: AutomatedReasoningPolicyMutation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "addType" in value:
        import capo_bedrock.types.automated_reasoning_policy_add_type_mutation

        out["addType"] = (
            capo_bedrock.types.automated_reasoning_policy_add_type_mutation._redact_sensitive(
                value["addType"]
            )
        )
    if "updateType" in value:
        import capo_bedrock.types.automated_reasoning_policy_update_type_mutation

        out["updateType"] = (
            capo_bedrock.types.automated_reasoning_policy_update_type_mutation._redact_sensitive(
                value["updateType"]
            )
        )
    if "deleteType" in value:
        import capo_bedrock.types.automated_reasoning_policy_delete_type_mutation

        out["deleteType"] = (
            capo_bedrock.types.automated_reasoning_policy_delete_type_mutation._redact_sensitive(
                value["deleteType"]
            )
        )
    if "addVariable" in value:
        import capo_bedrock.types.automated_reasoning_policy_add_variable_mutation

        out["addVariable"] = (
            capo_bedrock.types.automated_reasoning_policy_add_variable_mutation._redact_sensitive(
                value["addVariable"]
            )
        )
    if "updateVariable" in value:
        import capo_bedrock.types.automated_reasoning_policy_update_variable_mutation

        out["updateVariable"] = (
            capo_bedrock.types.automated_reasoning_policy_update_variable_mutation._redact_sensitive(
                value["updateVariable"]
            )
        )
    if "deleteVariable" in value:
        import capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation

        out["deleteVariable"] = (
            capo_bedrock.types.automated_reasoning_policy_delete_variable_mutation._redact_sensitive(
                value["deleteVariable"]
            )
        )
    if "addRule" in value:
        import capo_bedrock.types.automated_reasoning_policy_add_rule_mutation

        out["addRule"] = (
            capo_bedrock.types.automated_reasoning_policy_add_rule_mutation._redact_sensitive(
                value["addRule"]
            )
        )
    if "updateRule" in value:
        import capo_bedrock.types.automated_reasoning_policy_update_rule_mutation

        out["updateRule"] = (
            capo_bedrock.types.automated_reasoning_policy_update_rule_mutation._redact_sensitive(
                value["updateRule"]
            )
        )
    return out
