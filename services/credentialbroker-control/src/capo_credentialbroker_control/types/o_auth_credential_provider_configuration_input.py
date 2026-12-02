"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OAuthCredentialProviderConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.allowed_grant_types
    import capo_credentialbroker_control.types.allowed_session_binding_urls
    import capo_credentialbroker_control.types.o_auth_vendor_configuration_input
    import capo_credentialbroker_control.types.provider_encryption_configuration


class OAuthCredentialProviderConfigurationInput(TypedDict, closed=True):
    allowed_grant_types: NotRequired[
        "capo_credentialbroker_control.types.allowed_grant_types.AllowedGrantTypes"
    ]
    """<p>The grant types this provider is allowed to use. Required on create; omit on update to leave unchanged.</p>"""
    vendor_configuration_input: NotRequired[
        "capo_credentialbroker_control.types.o_auth_vendor_configuration_input.OAuthVendorConfigurationInput"
    ]
    """<p>Vendor-specific OAuth configuration (GitHub, Google, custom, and others). Required on create; omit on update to leave unchanged.</p>"""
    allowed_session_binding_urls: NotRequired[
        "capo_credentialbroker_control.types.allowed_session_binding_urls.AllowedSessionBindingUrls"
    ]
    """<p>Return URLs this provider accepts at the end of a user consent flow. Required when allowedGrantTypes includes AUTHORIZATION_CODE.</p>"""
    provider_encryption_configuration: NotRequired[
        "capo_credentialbroker_control.types.provider_encryption_configuration.ProviderEncryptionConfiguration"
    ]
    """<p>Overrides the pool-level customer-managed KMS key. Omit to leave the current encryption configuration unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: OAuthCredentialProviderConfigurationInput) -> dict:
    out: dict = {}
    if "allowed_grant_types" in value:
        import capo_credentialbroker_control.types.allowed_grant_types

        out["allowedGrantTypes"] = (
            capo_credentialbroker_control.types.allowed_grant_types.serialize_json(
                value["allowed_grant_types"]
            )
        )
    if "vendor_configuration_input" in value:
        import capo_credentialbroker_control.types.o_auth_vendor_configuration_input

        out["vendorConfigurationInput"] = (
            capo_credentialbroker_control.types.o_auth_vendor_configuration_input.serialize_json(
                value["vendor_configuration_input"]
            )
        )
    if "allowed_session_binding_urls" in value:
        import capo_credentialbroker_control.types.allowed_session_binding_urls

        out["allowedSessionBindingUrls"] = (
            capo_credentialbroker_control.types.allowed_session_binding_urls.serialize_json(
                value["allowed_session_binding_urls"]
            )
        )
    if "provider_encryption_configuration" in value:
        import capo_credentialbroker_control.types.provider_encryption_configuration

        out["providerEncryptionConfiguration"] = (
            capo_credentialbroker_control.types.provider_encryption_configuration.serialize_json(
                value["provider_encryption_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> OAuthCredentialProviderConfigurationInput:
    out: OAuthCredentialProviderConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("allowedGrantTypes") is not None:
        import capo_credentialbroker_control.types.allowed_grant_types

        out["allowed_grant_types"] = (
            capo_credentialbroker_control.types.allowed_grant_types.deserialize_json(
                data["allowedGrantTypes"]
            )
        )
    if data.get("vendorConfigurationInput") is not None:
        import capo_credentialbroker_control.types.o_auth_vendor_configuration_input

        out["vendor_configuration_input"] = (
            capo_credentialbroker_control.types.o_auth_vendor_configuration_input.deserialize_json(
                data["vendorConfigurationInput"]
            )
        )
    if data.get("allowedSessionBindingUrls") is not None:
        import capo_credentialbroker_control.types.allowed_session_binding_urls

        out["allowed_session_binding_urls"] = (
            capo_credentialbroker_control.types.allowed_session_binding_urls.deserialize_json(
                data["allowedSessionBindingUrls"]
            )
        )
    if data.get("providerEncryptionConfiguration") is not None:
        import capo_credentialbroker_control.types.provider_encryption_configuration

        out["provider_encryption_configuration"] = (
            capo_credentialbroker_control.types.provider_encryption_configuration.deserialize_json(
                data["providerEncryptionConfiguration"]
            )
        )
    return out


def redact_sensitive(
    value: OAuthCredentialProviderConfigurationInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "vendor_configuration_input" in value:
        import capo_credentialbroker_control.types.o_auth_vendor_configuration_input

        out["vendor_configuration_input"] = (
            capo_credentialbroker_control.types.o_auth_vendor_configuration_input.redact_sensitive(
                value["vendor_configuration_input"]
            )
        )
    return out
