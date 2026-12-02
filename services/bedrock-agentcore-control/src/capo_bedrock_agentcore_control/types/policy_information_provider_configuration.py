"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_capabilities
    import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider
    import capo_bedrock_agentcore_control.types.policy_information_provider_settings
    import capo_bedrock_agentcore_control.types.policy_information_provider_url


class PolicyInformationProviderConfiguration(TypedDict, closed=True):
    credential_provider: "capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.PolicyInformationProviderCredentialProvider"
    """<p>The credential provider that the policy engine uses to call the provider. It is one of the following:</p> <ul> <li> <p>For a third-party provider, the API key credential provider that stores your provider API key.</p> </li> <li> <p>For the built-in <code>BedrockGuardrails</code> provider, IAM. The policy engine calls Amazon Bedrock Guardrails with Amazon Web Services credentials instead of a credential provider.</p> </li> </ul>"""
    url: "capo_bedrock_agentcore_control.types.policy_information_provider_url.PolicyInformationProviderUrl"
    """<p>The URL through which the policy engine calls the provider. If you didn't specify a URL, the policy engine uses the provider's default URL.</p>"""
    settings: "capo_bedrock_agentcore_control.types.policy_information_provider_settings.PolicyInformationProviderSettings"
    """<p>The provider settings, keyed by setting name, including <code>windowSize</code>. You can't change these settings.</p>"""
    provider_capabilities: "capo_bedrock_agentcore_control.types.policy_information_provider_capabilities.PolicyInformationProviderCapabilities"
    """<p>The checks that the provider offers, keyed by check name, such as <code>CheckPoint::PromptAttack</code>. Policies call these checks in a guardrails condition block.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyInformationProviderConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider

    out["credentialProvider"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.serialize_json(
            value["credential_provider"]
        )
    )
    out["url"] = value["url"]
    import capo_bedrock_agentcore_control.types.policy_information_provider_settings

    out["settings"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_settings.serialize_json(
            value["settings"]
        )
    )
    import capo_bedrock_agentcore_control.types.policy_information_provider_capabilities

    out["providerCapabilities"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_capabilities.serialize_json(
            value["provider_capabilities"]
        )
    )
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderConfiguration:
    out: PolicyInformationProviderConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("credentialProvider") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider

        out["credential_provider"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.deserialize_json(
                data["credentialProvider"]
            )
        )
    else:
        out["credential_provider"] = {"$unknown": {"name": ""}}
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    if data.get("settings") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_settings

        out["settings"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_settings.deserialize_json(
                data["settings"]
            )
        )
    else:
        out["settings"] = {}
    if data.get("providerCapabilities") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_capabilities

        out["provider_capabilities"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_capabilities.deserialize_json(
                data["providerCapabilities"]
            )
        )
    else:
        out["provider_capabilities"] = {}
    return out
