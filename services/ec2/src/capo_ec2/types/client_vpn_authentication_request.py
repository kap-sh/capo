"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnAuthenticationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.certificate_authentication_request
    import capo_ec2.types.client_vpn_authentication_type
    import capo_ec2.types.directory_service_authentication_request
    import capo_ec2.types.federated_authentication_request


class ClientVpnAuthenticationRequest(TypedDict, closed=True):
    type: NotRequired[
        "capo_ec2.types.client_vpn_authentication_type.ClientVpnAuthenticationType"
    ]
    """<p>The type of client authentication to be used.</p>"""
    active_directory: NotRequired[
        "capo_ec2.types.directory_service_authentication_request.DirectoryServiceAuthenticationRequest"
    ]
    """<p>Information about the Active Directory to be used, if applicable. You must provide this information if <b>Type</b> is <code>directory-service-authentication</code>.</p>"""
    mutual_authentication: NotRequired[
        "capo_ec2.types.certificate_authentication_request.CertificateAuthenticationRequest"
    ]
    """<p>Information about the authentication certificates to be used, if applicable. You must provide this information if <b>Type</b> is <code>certificate-authentication</code>.</p>"""
    federated_authentication: NotRequired[
        "capo_ec2.types.federated_authentication_request.FederatedAuthenticationRequest"
    ]
    """<p>Information about the IAM SAML identity provider to be used, if applicable. You must provide this information if <b>Type</b> is <code>federated-authentication</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientVpnAuthenticationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_ec2.types.client_vpn_authentication_type

        capo_ec2.types.client_vpn_authentication_type._serialize_ec2_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "active_directory" in value:
        import capo_ec2.types.directory_service_authentication_request

        capo_ec2.types.directory_service_authentication_request._serialize_ec2_query(
            value["active_directory"], pairs, f"{key_prefix}ActiveDirectory"
        )
    if "mutual_authentication" in value:
        import capo_ec2.types.certificate_authentication_request

        capo_ec2.types.certificate_authentication_request._serialize_ec2_query(
            value["mutual_authentication"], pairs, f"{key_prefix}MutualAuthentication"
        )
    if "federated_authentication" in value:
        import capo_ec2.types.federated_authentication_request

        capo_ec2.types.federated_authentication_request._serialize_ec2_query(
            value["federated_authentication"],
            pairs,
            f"{key_prefix}FederatedAuthentication",
        )
