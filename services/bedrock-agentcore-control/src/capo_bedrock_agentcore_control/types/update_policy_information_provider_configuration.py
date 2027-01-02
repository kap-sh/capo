"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatePolicyInformationProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider
    import capo_bedrock_agentcore_control.types.updated_policy_information_provider_url


class UpdatePolicyInformationProviderConfiguration(TypedDict, closed=True):
    credential_provider: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.PolicyInformationProviderCredentialProvider"
    ]
    """<p>The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key.</p>"""
    url: NotRequired[
        "capo_bedrock_agentcore_control.types.updated_policy_information_provider_url.UpdatedPolicyInformationProviderUrl"
    ]
    """<p>The provider URL to set. For a provider with a default URL (<code>CheckPoint</code>, <code>PromptSecurity</code>, or <code>Zscaler</code>), send an empty object to return to the default URL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePolicyInformationProviderConfiguration) -> dict:
    out: dict = {}
    if "credential_provider" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider

        out["credentialProvider"] = (
            capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider._serialize_json(
                value["credential_provider"]
            )
        )
    if "url" in value:
        import capo_bedrock_agentcore_control.types.updated_policy_information_provider_url

        out["url"] = (
            capo_bedrock_agentcore_control.types.updated_policy_information_provider_url._serialize_json(
                value["url"]
            )
        )
    return out
