"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CreateCredentialProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_token
    import capo_credentialbroker_control.types.credential_provider_configuration_input
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.provider_name
    import capo_credentialbroker_control.types.tag_map


class CreateCredentialProviderRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>"""
    name: "capo_credentialbroker_control.types.provider_name.ProviderName"
    """<p>The name for the credential provider. Must be unique among the providers that currently exist in the same pool. You can change it later with UpdateCredentialProvider.</p>"""
    client_token: NotRequired[
        "capo_credentialbroker_control.types.client_token.ClientToken"
    ]
    """<p>SDK-populated idempotency token for safe retries.</p>"""
    provider_configuration_input: "capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput"
    """<p>Type-specific input configuration. Exactly one member must be set.</p>"""
    tags: NotRequired["capo_credentialbroker_control.types.tag_map.TagMap"]
    """<p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCredentialProviderRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    out["name"] = value["name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_credentialbroker_control.types.credential_provider_configuration_input

    out["providerConfigurationInput"] = (
        capo_credentialbroker_control.types.credential_provider_configuration_input._serialize_json(
            value["provider_configuration_input"]
        )
    )
    if "tags" in value:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateCredentialProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration_input" in value:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["provider_configuration_input"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input._redact_sensitive(
                value["provider_configuration_input"]
            )
        )
    return out
