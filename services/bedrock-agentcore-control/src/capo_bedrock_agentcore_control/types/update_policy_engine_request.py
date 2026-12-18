"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatePolicyEngineRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.resource_id
    import capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations
    import capo_bedrock_agentcore_control.types.updated_description


class UpdatePolicyEngineRequest(TypedDict, closed=True):
    policy_engine_id: "capo_bedrock_agentcore_control.types.resource_id.ResourceId"
    """<p>The unique identifier of the policy engine to be updated.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.updated_description.UpdatedDescription"
    ]
    """<p>The new description for the policy engine.</p>"""
    policy_information_provider_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations.UpdatePolicyInformationProviderConfigurations"
    ]
    """<p>Specifies the changes to make to the third-party guardrail providers registered on the policy engine, keyed by provider ID. Only the providers and fields that you include change. For each provider ID, do one of the following:</p> <ul> <li> <p>To register the provider or change its configuration, set the <code>providerConfiguration</code> field of the entry.</p> </li> <li> <p>To remove the provider from the policy engine, send an empty object as the entry. You can't remove a provider while a policy in the policy engine depends on it.</p> </li> </ul> <p>Valid provider IDs are <code>CheckPoint</code>, <code>Netskope</code>, <code>PromptSecurity</code>, <code>Rubrik</code>, and <code>Zscaler</code>. You can't include the built-in <code>BedrockGuardrails</code> provider in this map.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatePolicyEngineRequest) -> dict:
    out: dict = {}
    if "description" in value:
        import capo_bedrock_agentcore_control.types.updated_description

        out["description"] = (
            capo_bedrock_agentcore_control.types.updated_description.serialize_json(
                value["description"]
            )
        )
    if "policy_information_provider_configuration" in value:
        import capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations

        out["policyInformationProviderConfiguration"] = (
            capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations.serialize_json(
                value["policy_information_provider_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatePolicyEngineRequest:
    out: UpdatePolicyEngineRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyEngineId") is not None:
        out["policy_engine_id"] = data["policyEngineId"]
    else:
        out["policy_engine_id"] = ""
    if data.get("description") is not None:
        import capo_bedrock_agentcore_control.types.updated_description

        out["description"] = (
            capo_bedrock_agentcore_control.types.updated_description.deserialize_json(
                data["description"]
            )
        )
    if data.get("policyInformationProviderConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations

        out["policy_information_provider_configuration"] = (
            capo_bedrock_agentcore_control.types.update_policy_information_provider_configurations.deserialize_json(
                data["policyInformationProviderConfiguration"]
            )
        )
    return out


def redact_sensitive(value: UpdatePolicyEngineRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        import capo_bedrock_agentcore_control.types.updated_description

        out["description"] = (
            capo_bedrock_agentcore_control.types.updated_description.redact_sensitive(
                value["description"]
            )
        )
    return out
