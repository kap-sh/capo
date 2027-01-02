"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdateOauth2CredentialProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.credential_provider_name
    import capo_bedrock_agentcore_control.types.credential_provider_vendor_type
    import capo_bedrock_agentcore_control.types.oauth2_provider_config_input


class UpdateOauth2CredentialProviderRequest(TypedDict, closed=True):
    name: "capo_bedrock_agentcore_control.types.credential_provider_name.CredentialProviderName"
    """<p>The name of the OAuth2 credential provider to update.</p>"""
    credential_provider_vendor: "capo_bedrock_agentcore_control.types.credential_provider_vendor_type.CredentialProviderVendorType"
    """<p>The vendor of the OAuth2 credential provider.</p>"""
    oauth2_provider_config_input: "capo_bedrock_agentcore_control.types.oauth2_provider_config_input.Oauth2ProviderConfigInput"
    """<p>The configuration input for the OAuth2 provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOauth2CredentialProviderRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_bedrock_agentcore_control.types.credential_provider_vendor_type

    out["credentialProviderVendor"] = (
        capo_bedrock_agentcore_control.types.credential_provider_vendor_type._serialize_json(
            value["credential_provider_vendor"]
        )
    )
    import capo_bedrock_agentcore_control.types.oauth2_provider_config_input

    out["oauth2ProviderConfigInput"] = (
        capo_bedrock_agentcore_control.types.oauth2_provider_config_input._serialize_json(
            value["oauth2_provider_config_input"]
        )
    )
    return out


def _redact_sensitive(value: UpdateOauth2CredentialProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauth2_provider_config_input" in value:
        import capo_bedrock_agentcore_control.types.oauth2_provider_config_input

        out["oauth2_provider_config_input"] = (
            capo_bedrock_agentcore_control.types.oauth2_provider_config_input._redact_sensitive(
                value["oauth2_provider_config_input"]
            )
        )
    return out
