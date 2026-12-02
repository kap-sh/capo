"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OAuthCredentialProviderConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.allowed_grant_types
    import capo_credentialbroker_control.types.allowed_session_binding_urls
    import capo_credentialbroker_control.types.callback_urls
    import capo_credentialbroker_control.types.encryption_configuration
    import capo_credentialbroker_control.types.encryption_source
    import capo_credentialbroker_control.types.idc_instance_arn
    import capo_credentialbroker_control.types.identity_center_application_arn
    import capo_credentialbroker_control.types.o_auth_vendor_configuration_output


class OAuthCredentialProviderConfigurationOutput(TypedDict, closed=True):
    allowed_grant_types: (
        "capo_credentialbroker_control.types.allowed_grant_types.AllowedGrantTypes"
    )
    """<p>The grant types this credential provider is allowed to use. A token request naming a grant that is not in this list is rejected.</p>"""
    vendor_configuration_output: NotRequired[
        "capo_credentialbroker_control.types.o_auth_vendor_configuration_output.OAuthVendorConfigurationOutput"
    ]
    """<p>Resolved discovery and redacted client authentication details.</p>"""
    encryption_configuration: NotRequired[
        "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters.</p>"""
    encryption_source: NotRequired[
        "capo_credentialbroker_control.types.encryption_source.EncryptionSource"
    ]
    """<p>Whether encryptionConfiguration comes from the pool or the provider override.</p>"""
    identity_center_application_arn: NotRequired[
        "capo_credentialbroker_control.types.identity_center_application_arn.IdentityCenterApplicationArn"
    ]
    """<p>Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value.</p>"""
    idc_instance_arn: NotRequired[
        "capo_credentialbroker_control.types.idc_instance_arn.IdcInstanceArn"
    ]
    """<p>Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool.</p>"""
    allowed_session_binding_urls: NotRequired[
        "capo_credentialbroker_control.types.allowed_session_binding_urls.AllowedSessionBindingUrls"
    ]
    """<p>The return URLs this provider accepts at the end of a user consent flow, as configured at creation. Present only when the provider allows the AUTHORIZATION_CODE grant.</p>"""
    callback_urls: NotRequired[
        "capo_credentialbroker_control.types.callback_urls.CallbackUrls"
    ]
    """<p>Redirect URIs to register with the authorization server as allowed callbacks for this provider. These are the URLs the authorization server redirects a user to after they complete the authorization flow. Present only when the provider allows the AUTHORIZATION_CODE grant.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: OAuthCredentialProviderConfigurationOutput) -> dict:
    out: dict = {}
    import capo_credentialbroker_control.types.allowed_grant_types

    out["allowedGrantTypes"] = (
        capo_credentialbroker_control.types.allowed_grant_types.serialize_json(
            value["allowed_grant_types"]
        )
    )
    if "vendor_configuration_output" in value:
        import capo_credentialbroker_control.types.o_auth_vendor_configuration_output

        out["vendorConfigurationOutput"] = (
            capo_credentialbroker_control.types.o_auth_vendor_configuration_output.serialize_json(
                value["vendor_configuration_output"]
            )
        )
    if "encryption_configuration" in value:
        import capo_credentialbroker_control.types.encryption_configuration

        out["encryptionConfiguration"] = (
            capo_credentialbroker_control.types.encryption_configuration.serialize_json(
                value["encryption_configuration"]
            )
        )
    if "encryption_source" in value:
        import capo_credentialbroker_control.types.encryption_source

        out["encryptionSource"] = (
            capo_credentialbroker_control.types.encryption_source.serialize_json(
                value["encryption_source"]
            )
        )
    if "identity_center_application_arn" in value:
        out["identityCenterApplicationArn"] = value["identity_center_application_arn"]
    if "idc_instance_arn" in value:
        out["idcInstanceArn"] = value["idc_instance_arn"]
    if "allowed_session_binding_urls" in value:
        import capo_credentialbroker_control.types.allowed_session_binding_urls

        out["allowedSessionBindingUrls"] = (
            capo_credentialbroker_control.types.allowed_session_binding_urls.serialize_json(
                value["allowed_session_binding_urls"]
            )
        )
    if "callback_urls" in value:
        import capo_credentialbroker_control.types.callback_urls

        out["callbackUrls"] = (
            capo_credentialbroker_control.types.callback_urls.serialize_json(
                value["callback_urls"]
            )
        )
    return out


def deserialize_json(data: dict) -> OAuthCredentialProviderConfigurationOutput:
    out: OAuthCredentialProviderConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("allowedGrantTypes") is not None:
        import capo_credentialbroker_control.types.allowed_grant_types

        out["allowed_grant_types"] = (
            capo_credentialbroker_control.types.allowed_grant_types.deserialize_json(
                data["allowedGrantTypes"]
            )
        )
    else:
        out["allowed_grant_types"] = []
    if data.get("vendorConfigurationOutput") is not None:
        import capo_credentialbroker_control.types.o_auth_vendor_configuration_output

        out["vendor_configuration_output"] = (
            capo_credentialbroker_control.types.o_auth_vendor_configuration_output.deserialize_json(
                data["vendorConfigurationOutput"]
            )
        )
    if data.get("encryptionConfiguration") is not None:
        import capo_credentialbroker_control.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_credentialbroker_control.types.encryption_configuration.deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    if data.get("encryptionSource") is not None:
        import capo_credentialbroker_control.types.encryption_source

        out["encryption_source"] = (
            capo_credentialbroker_control.types.encryption_source.deserialize_json(
                data["encryptionSource"]
            )
        )
    if data.get("identityCenterApplicationArn") is not None:
        out["identity_center_application_arn"] = data["identityCenterApplicationArn"]
    if data.get("idcInstanceArn") is not None:
        out["idc_instance_arn"] = data["idcInstanceArn"]
    if data.get("allowedSessionBindingUrls") is not None:
        import capo_credentialbroker_control.types.allowed_session_binding_urls

        out["allowed_session_binding_urls"] = (
            capo_credentialbroker_control.types.allowed_session_binding_urls.deserialize_json(
                data["allowedSessionBindingUrls"]
            )
        )
    if data.get("callbackUrls") is not None:
        import capo_credentialbroker_control.types.callback_urls

        out["callback_urls"] = (
            capo_credentialbroker_control.types.callback_urls.deserialize_json(
                data["callbackUrls"]
            )
        )
    return out
