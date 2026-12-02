"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#UpdateCredentialProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_provider_configuration_input
    import capo_credentialbroker_control.types.credential_provider_identifier
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.provider_name


class UpdateCredentialProviderRequest(TypedDict, closed=True):
    credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier"
    """<p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>"""
    credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier"
    """<p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>"""
    name: NotRequired["capo_credentialbroker_control.types.provider_name.ProviderName"]
    """<p>Rename the provider. If provided, MUST be unique within the pool; omitting leaves the name unchanged.</p>"""
    provider_configuration_input: NotRequired[
        "capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput"
    ]
    """<p>Type-specific fields to update. Omit to change only the name; within that member, omit any field to leave it unchanged. The member must match the provider's existing type.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCredentialProviderRequest) -> dict:
    out: dict = {}
    out["credentialProviderPoolIdentifier"] = value[
        "credential_provider_pool_identifier"
    ]
    out["credentialProviderIdentifier"] = value["credential_provider_identifier"]
    if "name" in value:
        out["name"] = value["name"]
    if "provider_configuration_input" in value:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["providerConfigurationInput"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input.serialize_json(
                value["provider_configuration_input"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateCredentialProviderRequest:
    out: UpdateCredentialProviderRequest = {}  # type: ignore[typeddict-item]
    if data.get("credentialProviderPoolIdentifier") is not None:
        out["credential_provider_pool_identifier"] = data[
            "credentialProviderPoolIdentifier"
        ]
    else:
        out["credential_provider_pool_identifier"] = ""
    if data.get("credentialProviderIdentifier") is not None:
        out["credential_provider_identifier"] = data["credentialProviderIdentifier"]
    else:
        out["credential_provider_identifier"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("providerConfigurationInput") is not None:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["provider_configuration_input"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input.deserialize_json(
                data["providerConfigurationInput"]
            )
        )
    return out


def redact_sensitive(value: UpdateCredentialProviderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration_input" in value:
        import capo_credentialbroker_control.types.credential_provider_configuration_input

        out["provider_configuration_input"] = (
            capo_credentialbroker_control.types.credential_provider_configuration_input.redact_sensitive(
                value["provider_configuration_input"]
            )
        )
    return out
