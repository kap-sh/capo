"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.cedar_policy
    import capo_bedrock_agentcore_control.types.policy_generation_details
    import capo_bedrock_agentcore_control.types.policy_statement


class PolicyDefinitionCedarMember(TypedDict, closed=True):
    cedar: "capo_bedrock_agentcore_control.types.cedar_policy.CedarPolicy"


class PolicyDefinitionPolicyGenerationMember(TypedDict, closed=True):
    policyGeneration: "capo_bedrock_agentcore_control.types.policy_generation_details.PolicyGenerationDetails"


class PolicyDefinitionPolicyMember(TypedDict, closed=True):
    policy: "capo_bedrock_agentcore_control.types.policy_statement.PolicyStatement"


PolicyDefinition: TypeAlias = (
    PolicyDefinitionCedarMember
    | PolicyDefinitionPolicyGenerationMember
    | PolicyDefinitionPolicyMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PolicyDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cedar" in value:
        import capo_bedrock_agentcore_control.types.cedar_policy

        return {
            "cedar": capo_bedrock_agentcore_control.types.cedar_policy._serialize_json(
                value["cedar"]
            )
        }
    elif "policyGeneration" in value:
        import capo_bedrock_agentcore_control.types.policy_generation_details

        return {
            "policyGeneration": capo_bedrock_agentcore_control.types.policy_generation_details._serialize_json(
                value["policyGeneration"]
            )
        }
    elif "policy" in value:
        import capo_bedrock_agentcore_control.types.policy_statement

        return {
            "policy": capo_bedrock_agentcore_control.types.policy_statement._serialize_json(
                value["policy"]
            )
        }
    else:
        raise SerializationError("PolicyDefinition: no variant present")


def _deserialize_json(data: dict) -> PolicyDefinition:
    if data.get("cedar") is not None:
        import capo_bedrock_agentcore_control.types.cedar_policy

        return {
            "cedar": capo_bedrock_agentcore_control.types.cedar_policy._deserialize_json(
                data["cedar"]
            )
        }
    elif data.get("policyGeneration") is not None:
        import capo_bedrock_agentcore_control.types.policy_generation_details

        return {
            "policyGeneration": capo_bedrock_agentcore_control.types.policy_generation_details._deserialize_json(
                data["policyGeneration"]
            )
        }
    elif data.get("policy") is not None:
        import capo_bedrock_agentcore_control.types.policy_statement

        return {
            "policy": capo_bedrock_agentcore_control.types.policy_statement._deserialize_json(
                data["policy"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PolicyDefinition: no recognized variant key")
