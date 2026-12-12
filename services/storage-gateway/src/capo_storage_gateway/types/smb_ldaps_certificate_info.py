"""Generated from Smithy shape ``com.amazonaws.storagegateway#SMBLdapsCertificateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.smb_ldaps_certificate_name
    import capo_storage_gateway.types.time


class SMBLdapsCertificateInfo(TypedDict, closed=True):
    common_name: NotRequired[
        "capo_storage_gateway.types.smb_ldaps_certificate_name.SMBLdapsCertificateName"
    ]
    """<p>The common name (CN) of the certificate subject, or the full subject distinguished name if the subject has no CN.</p>"""
    issuer: NotRequired[
        "capo_storage_gateway.types.smb_ldaps_certificate_name.SMBLdapsCertificateName"
    ]
    """<p>The common name (CN) of the certificate issuer, or the full issuer distinguished name if the issuer has no CN.</p>"""
    expires_at: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The date and time when the certificate expires.</p>"""
    imported_at: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The date and time when the gateway accepted the bundle that contains this certificate. All certificates in one bundle have the same value.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SMBLdapsCertificateInfo) -> dict:
    out: dict = {}
    if "common_name" in value:
        out["CommonName"] = value["common_name"]
    if "issuer" in value:
        out["Issuer"] = value["issuer"]
    if "expires_at" in value:
        import capo_storage_gateway.types.time

        out["ExpiresAt"] = capo_storage_gateway.types.time.serialize_aws_json_1_1(
            value["expires_at"]
        )
    if "imported_at" in value:
        import capo_storage_gateway.types.time

        out["ImportedAt"] = capo_storage_gateway.types.time.serialize_aws_json_1_1(
            value["imported_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SMBLdapsCertificateInfo:
    out: SMBLdapsCertificateInfo = {}  # type: ignore[typeddict-item]
    if data.get("CommonName") is not None:
        out["common_name"] = data["CommonName"]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    if data.get("ExpiresAt") is not None:
        import capo_storage_gateway.types.time

        out["expires_at"] = capo_storage_gateway.types.time.deserialize_aws_json_1_1(
            data["ExpiresAt"]
        )
    if data.get("ImportedAt") is not None:
        import capo_storage_gateway.types.time

        out["imported_at"] = capo_storage_gateway.types.time.deserialize_aws_json_1_1(
            data["ImportedAt"]
        )
    return out
