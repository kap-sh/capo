"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.certificate_authentication
    import capo_ec2.types.client_vpn_authentication_type
    import capo_ec2.types.directory_service_authentication
    import capo_ec2.types.federated_authentication


class ClientVpnAuthentication(TypedDict, closed=True):
    type: NotRequired[
        "capo_ec2.types.client_vpn_authentication_type.ClientVpnAuthenticationType"
    ]
    """<p>The authentication type used.</p>"""
    active_directory: NotRequired[
        "capo_ec2.types.directory_service_authentication.DirectoryServiceAuthentication"
    ]
    """<p>Information about the Active Directory, if applicable.</p>"""
    mutual_authentication: NotRequired[
        "capo_ec2.types.certificate_authentication.CertificateAuthentication"
    ]
    """<p>Information about the authentication certificates, if applicable.</p>"""
    federated_authentication: NotRequired[
        "capo_ec2.types.federated_authentication.FederatedAuthentication"
    ]
    """<p>Information about the IAM SAML identity provider, if applicable.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ClientVpnAuthentication:
    out: ClientVpnAuthentication = {}  # type: ignore[typeddict-item]
    child_type = el.find("type")
    if child_type is not None:
        import capo_ec2.types.client_vpn_authentication_type

        out["type"] = (
            capo_ec2.types.client_vpn_authentication_type._deserialize_ec2_query(
                child_type
            )
        )
    child_active_directory = el.find("activeDirectory")
    if child_active_directory is not None:
        import capo_ec2.types.directory_service_authentication

        out["active_directory"] = (
            capo_ec2.types.directory_service_authentication._deserialize_ec2_query(
                child_active_directory
            )
        )
    child_mutual_authentication = el.find("mutualAuthentication")
    if child_mutual_authentication is not None:
        import capo_ec2.types.certificate_authentication

        out["mutual_authentication"] = (
            capo_ec2.types.certificate_authentication._deserialize_ec2_query(
                child_mutual_authentication
            )
        )
    child_federated_authentication = el.find("federatedAuthentication")
    if child_federated_authentication is not None:
        import capo_ec2.types.federated_authentication

        out["federated_authentication"] = (
            capo_ec2.types.federated_authentication._deserialize_ec2_query(
                child_federated_authentication
            )
        )
    return out
