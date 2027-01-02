"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateOauth2CredentialProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.credential_provider_name
    import capo_bedrock_agentcore_control.types.credential_provider_vendor_type
    import capo_bedrock_agentcore_control.types.oauth2_provider_config_input
    import capo_bedrock_agentcore_control.types.tags_map


class CreateOauth2CredentialProviderRequest(TypedDict, closed=True):
    name: "capo_bedrock_agentcore_control.types.credential_provider_name.CredentialProviderName"
    """<p>The name of the OAuth2 credential provider. The name must be unique within your account.</p>"""
    credential_provider_vendor: "capo_bedrock_agentcore_control.types.credential_provider_vendor_type.CredentialProviderVendorType"
    """<p>The vendor of the OAuth2 credential provider. This specifies which OAuth2 implementation to use.</p>"""
    oauth2_provider_config_input: "capo_bedrock_agentcore_control.types.oauth2_provider_config_input.Oauth2ProviderConfigInput"
    """<p>The configuration settings for the OAuth2 provider, including client ID, client secret, and other vendor-specific settings.</p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to assign to the OAuth2 credential provider. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOauth2CredentialProviderRequest) -> dict:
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
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateOauth2CredentialProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oauth2_provider_config_input" in value:
        import capo_bedrock_agentcore_control.types.oauth2_provider_config_input

        out["oauth2_provider_config_input"] = (
            capo_bedrock_agentcore_control.types.oauth2_provider_config_input._redact_sensitive(
                value["oauth2_provider_config_input"]
            )
        )
    return out
