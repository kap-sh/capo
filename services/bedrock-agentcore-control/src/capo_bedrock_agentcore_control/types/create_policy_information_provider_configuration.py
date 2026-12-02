"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreatePolicyInformationProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider
    import capo_bedrock_agentcore_control.types.policy_information_provider_url


class CreatePolicyInformationProviderConfiguration(TypedDict, closed=True):
    credential_provider: "capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.PolicyInformationProviderCredentialProvider"
    """<p>The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key.</p>"""
    url: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_url.PolicyInformationProviderUrl"
    ]
    """<p>The URL of your provider endpoint. If you omit it, <code>CheckPoint</code>, <code>PromptSecurity</code>, and <code>Zscaler</code> use their default URL. Netskope and Rubrik have no default URL, so you must specify it. The URL must use HTTPS and must not include a port. Its host name must match the provider:</p> <dl> <dt>CheckPoint</dt> <dd> <p> <code>https://api.lakera.ai</code>, which is also the default.</p> </dd> <dt>Netskope</dt> <dd> <p>The API URL of your Netskope tenant, <code>https://<i>tenant</i>.goskope.com/api/v2</code>. Required.</p> </dd> <dt>PromptSecurity</dt> <dd> <p>The regional host name of your Prompt Security tenant, <code>https://<i>region</i>.prompt.security</code>. The default is <code>https://useast.prompt.security</code>.</p> </dd> <dt>Rubrik</dt> <dd> <p>The moderation webhook URL of your Rubrik Agent Cloud tenant, on a host name such as <code>webhooks.air-prod.predibase.com</code>. Required.</p> </dd> <dt>Zscaler</dt> <dd> <p> <code>https://api.zseclipse.net</code>, which is the default, or a regional host name such as <code>https://api.us1.zseclipse.net</code>.</p> </dd> </dl>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreatePolicyInformationProviderConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider

    out["credentialProvider"] = (
        capo_bedrock_agentcore_control.types.policy_information_provider_credential_provider.serialize_json(
            value["credential_provider"]
        )
    )
    if "url" in value:
        out["url"] = value["url"]
    return out


def deserialize_json(data: dict) -> CreatePolicyInformationProviderConfiguration:
    out: CreatePolicyInformationProviderConfiguration = {}  # type: ignore[typeddict-item]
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
    return out
