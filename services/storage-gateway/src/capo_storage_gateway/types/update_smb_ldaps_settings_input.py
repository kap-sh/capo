"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateSMBLdapsSettingsInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.ldap_transport
    import capo_storage_gateway.types.ldaps_ca_certificate_bundle


class UpdateSMBLdapsSettingsInput(TypedDict, closed=True):
    gateway_arn: "capo_storage_gateway.types.gateway_arn.GatewayARN"
    """<p>The Amazon Resource Name (ARN) of the gateway. Use the <a>ListGateways</a> operation to return a list of gateways for your account and Amazon Web Services Region.</p>"""
    transport: "capo_storage_gateway.types.ldap_transport.LdapTransport"
    """<p>The transport that the gateway uses to communicate with your Active Directory domain controllers. This parameter has no default, so specify it in every call, including a call that only replaces the bundle.</p> <p>Valid values:</p> <ul> <li> <p> <code>LDAP</code>: The gateway uses LDAP on TCP and UDP port 389.</p> </li> <li> <p> <code>LDAPS</code>: The gateway uses LDAP over TLS on TCP port 636 and validates the domain controller certificate against the CA certificates in the stored bundle and the domain controller's FQDN. A bundle must be included in the request or already stored on the gateway.</p> </li> </ul>"""
    ldaps_ca_certificate_bundle: NotRequired[
        "capo_storage_gateway.types.ldaps_ca_certificate_bundle.LdapsCaCertificateBundle"
    ]
    """<p>The CA certificates that the gateway trusts when it connects to your domain controllers over LDAPS. If you omit this parameter, the gateway keeps the bundle that it stores. Specify 1 to 10 X.509 certificates in one string of up to 32,768 characters, each as its own PEM certificate block starting on a new line. If the certificate bundle has more than 10 certificates, the request fails with <code>LdapsCertificateInvalid</code>.</p> <p>If you specify this parameter, it replaces the stored bundle. If you specify it with <code>LDAP</code>, the gateway validates and stores it for a later switch to <code>LDAPS</code>. You can't delete a stored bundle. The gateway ignores it while the transport is <code>LDAP</code>.</p> <p>Specify CA certificates, not a domain controller's own certificate, unless the domain controller uses a self-signed certificate. Don't include a private key.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSMBLdapsSettingsInput) -> dict:
    out: dict = {}
    out["GatewayARN"] = value["gateway_arn"]
    import capo_storage_gateway.types.ldap_transport

    out["Transport"] = capo_storage_gateway.types.ldap_transport.serialize_aws_json_1_1(
        value["transport"]
    )
    if "ldaps_ca_certificate_bundle" in value:
        out["LdapsCaCertificateBundle"] = value["ldaps_ca_certificate_bundle"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSMBLdapsSettingsInput:
    out: UpdateSMBLdapsSettingsInput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    else:
        out["gateway_arn"] = ""
    if data.get("Transport") is not None:
        import capo_storage_gateway.types.ldap_transport

        out["transport"] = (
            capo_storage_gateway.types.ldap_transport.deserialize_aws_json_1_1(
                data["Transport"]
            )
        )
    else:
        import typing

        out["transport"] = typing.cast(
            "capo_storage_gateway.types.ldap_transport.LdapTransport", ""
        )
    if data.get("LdapsCaCertificateBundle") is not None:
        out["ldaps_ca_certificate_bundle"] = data["LdapsCaCertificateBundle"]
    return out


def redact_sensitive(value: UpdateSMBLdapsSettingsInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ldaps_ca_certificate_bundle" in value:
        out["ldaps_ca_certificate_bundle"] = "*** Sensitive Data Redacted ***"
    return out
