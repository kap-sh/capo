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
def serialize_json(value: CreateCredentialProviderRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    out["name"] = value["name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_credentialbroker_control.types.credential_provider_configuration_input

    out["providerConfigurationInput"] = (
        capo_credentialbroker_control.types.credential_provider_configuration_input.serialize_json(
            value["provider_configuration_input"]
        )
    )
    if "tags" in value:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> CreateCredentialProviderRequest:
    out: CreateCredentialProviderRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("providerConfigurationInput") is not None:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["provider_configuration_input"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input.deserialize_json(
                data["providerConfigurationInput"]
            )
        )
    else:
        out["provider_configuration_input"] = {"$unknown": {"name": ""}}
    if data.get("tags") is not None:
        import capo_credentialbroker_control.types.tag_map

        out["tags"] = capo_credentialbroker_control.types.tag_map.deserialize_json(
            data["tags"]
        )
    return out


def redact_sensitive(value: CreateCredentialProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration_input" in value:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["provider_configuration_input"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input.redact_sensitive(
                value["provider_configuration_input"]
            )
        )
    return out
