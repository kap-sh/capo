"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ServerCertificateConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.check_certificate_revocation_status_actions
    import capo_network_firewall.types.decryption_action
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.server_certificate_scopes
    import capo_network_firewall.types.server_certificates


class ServerCertificateConfiguration(TypedDict, closed=True):
    server_certificates: NotRequired[
        "capo_network_firewall.types.server_certificates.ServerCertificates"
    ]
    """<p>The list of server certificates to use for inbound SSL/TLS inspection.</p>"""
    scopes: NotRequired[
        "capo_network_firewall.types.server_certificate_scopes.ServerCertificateScopes"
    ]
    """<p>A list of scopes.</p>"""
    certificate_authority_arn: NotRequired[
        "capo_network_firewall.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the imported certificate authority (CA) certificate within Certificate Manager (ACM) to use for outbound SSL/TLS inspection.</p> <p>The following limitations apply:</p> <ul> <li> <p>You can use CA certificates that you imported into ACM, but you can't generate CA certificates with ACM.</p> </li> <li> <p>You can't use certificates issued by Private Certificate Authority.</p> </li> </ul> <p>For more information about configuring certificates for outbound inspection, see <a href="https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection-certificate-requirements.html">Using SSL/TLS certificates with TLS inspection configurations</a> in the <i>Network Firewall Developer Guide</i>. </p> <p>For information about working with certificates in ACM, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html">Importing certificates</a> in the <i>Certificate Manager User Guide</i>.</p>"""
    check_certificate_revocation_status: NotRequired[
        "capo_network_firewall.types.check_certificate_revocation_status_actions.CheckCertificateRevocationStatusActions"
    ]
    """<p>When enabled, Network Firewall checks if the server certificate presented by the server in the SSL/TLS connection has a revoked or unkown status. If the certificate has an unknown or revoked status, you must specify the actions that Network Firewall takes on outbound traffic. To check the certificate revocation status, you must also specify a <code>CertificateAuthorityArn</code> in <a>ServerCertificateConfiguration</a>.</p>"""
    default_decryption_behavior: NotRequired[
        "capo_network_firewall.types.decryption_action.DecryptionAction"
    ]
    """<p>What the firewall does with SSL/TLS traffic that doesn't match any scope in this server certificate configuration. This setting applies only to proxy mode firewalls. If you don't specify a value, the firewall uses <code>BYPASS</code>. You can choose from the following values:</p> <ul> <li> <p> <code>BYPASS</code> - The firewall doesn't decrypt the traffic.</p> </li> <li> <p> <code>DECRYPT</code> - The firewall decrypts the traffic for inspection. You can use <code>DECRYPT</code> only if every scope in the configuration sets <code>DeploymentMode</code> to <code>EXPLICIT_PROXY_ONLY</code>.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ServerCertificateConfiguration) -> dict:
    out: dict = {}
    if "server_certificates" in value:
        import capo_network_firewall.types.server_certificates

        out["ServerCertificates"] = (
            capo_network_firewall.types.server_certificates._serialize_aws_json_1_0(
                value["server_certificates"]
            )
        )
    if "scopes" in value:
        import capo_network_firewall.types.server_certificate_scopes

        out["Scopes"] = (
            capo_network_firewall.types.server_certificate_scopes._serialize_aws_json_1_0(
                value["scopes"]
            )
        )
    if "certificate_authority_arn" in value:
        out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "check_certificate_revocation_status" in value:
        import capo_network_firewall.types.check_certificate_revocation_status_actions

        out["CheckCertificateRevocationStatus"] = (
            capo_network_firewall.types.check_certificate_revocation_status_actions._serialize_aws_json_1_0(
                value["check_certificate_revocation_status"]
            )
        )
    if "default_decryption_behavior" in value:
        import capo_network_firewall.types.decryption_action

        out["DefaultDecryptionBehavior"] = (
            capo_network_firewall.types.decryption_action._serialize_aws_json_1_0(
                value["default_decryption_behavior"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ServerCertificateConfiguration:
    out: ServerCertificateConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ServerCertificates") is not None:
        import capo_network_firewall.types.server_certificates

        out["server_certificates"] = (
            capo_network_firewall.types.server_certificates._deserialize_aws_json_1_0(
                data["ServerCertificates"]
            )
        )
    if data.get("Scopes") is not None:
        import capo_network_firewall.types.server_certificate_scopes

        out["scopes"] = (
            capo_network_firewall.types.server_certificate_scopes._deserialize_aws_json_1_0(
                data["Scopes"]
            )
        )
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("CheckCertificateRevocationStatus") is not None:
        import capo_network_firewall.types.check_certificate_revocation_status_actions

        out["check_certificate_revocation_status"] = (
            capo_network_firewall.types.check_certificate_revocation_status_actions._deserialize_aws_json_1_0(
                data["CheckCertificateRevocationStatus"]
            )
        )
    if data.get("DefaultDecryptionBehavior") is not None:
        import capo_network_firewall.types.decryption_action

        out["default_decryption_behavior"] = (
            capo_network_firewall.types.decryption_action._deserialize_aws_json_1_0(
                data["DefaultDecryptionBehavior"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServerCertificateConfiguration) -> dict:
    out: dict = {}
    if "server_certificates" in value:
        import capo_network_firewall.types.server_certificates

        out["ServerCertificates"] = (
            capo_network_firewall.types.server_certificates._serialize_cbor(
                value["server_certificates"]
            )
        )
    if "scopes" in value:
        import capo_network_firewall.types.server_certificate_scopes

        out["Scopes"] = (
            capo_network_firewall.types.server_certificate_scopes._serialize_cbor(
                value["scopes"]
            )
        )
    if "certificate_authority_arn" in value:
        out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "check_certificate_revocation_status" in value:
        import capo_network_firewall.types.check_certificate_revocation_status_actions

        out["CheckCertificateRevocationStatus"] = (
            capo_network_firewall.types.check_certificate_revocation_status_actions._serialize_cbor(
                value["check_certificate_revocation_status"]
            )
        )
    if "default_decryption_behavior" in value:
        import capo_network_firewall.types.decryption_action

        out["DefaultDecryptionBehavior"] = (
            capo_network_firewall.types.decryption_action._serialize_cbor(
                value["default_decryption_behavior"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> ServerCertificateConfiguration:
    out: ServerCertificateConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ServerCertificates") is not None:
        import capo_network_firewall.types.server_certificates

        out["server_certificates"] = (
            capo_network_firewall.types.server_certificates._deserialize_cbor(
                data["ServerCertificates"]
            )
        )
    if data.get("Scopes") is not None:
        import capo_network_firewall.types.server_certificate_scopes

        out["scopes"] = (
            capo_network_firewall.types.server_certificate_scopes._deserialize_cbor(
                data["Scopes"]
            )
        )
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("CheckCertificateRevocationStatus") is not None:
        import capo_network_firewall.types.check_certificate_revocation_status_actions

        out["check_certificate_revocation_status"] = (
            capo_network_firewall.types.check_certificate_revocation_status_actions._deserialize_cbor(
                data["CheckCertificateRevocationStatus"]
            )
        )
    if data.get("DefaultDecryptionBehavior") is not None:
        import capo_network_firewall.types.decryption_action

        out["default_decryption_behavior"] = (
            capo_network_firewall.types.decryption_action._deserialize_cbor(
                data["DefaultDecryptionBehavior"]
            )
        )
    return out
