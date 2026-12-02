"""Generated from Smithy shape ``com.amazonaws.acm#RevokeMemberIssuedCertificateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_serial_number
    import capo_acm.types.member_certificate_authority_arn
    import capo_acm.types.private_ca_revocation_reason


class RevokeMemberIssuedCertificateInput(TypedDict, closed=True):
    certificate_authority_arn: (
        "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn"
    )
    """The ARN of the certificate authority that issued the certificate."""
    certificate_serial: (
        "capo_acm.types.certificate_serial_number.CertificateSerialNumber"
    )
    """The serial number of the certificate to revoke."""
    revocation_reason: (
        "capo_acm.types.private_ca_revocation_reason.PrivateCaRevocationReason"
    )
    """Why the certificate is revoked."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RevokeMemberIssuedCertificateInput) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    out["CertificateSerial"] = value["certificate_serial"]
    import capo_acm.types.private_ca_revocation_reason

    out["RevocationReason"] = (
        capo_acm.types.private_ca_revocation_reason.serialize_aws_json_1_1(
            value["revocation_reason"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> RevokeMemberIssuedCertificateInput:
    out: RevokeMemberIssuedCertificateInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("CertificateSerial") is not None:
        out["certificate_serial"] = data["CertificateSerial"]
    else:
        out["certificate_serial"] = ""
    if data.get("RevocationReason") is not None:
        import capo_acm.types.private_ca_revocation_reason

        out["revocation_reason"] = (
            capo_acm.types.private_ca_revocation_reason.deserialize_aws_json_1_1(
                data["RevocationReason"]
            )
        )
    else:
        import typing

        out["revocation_reason"] = typing.cast(
            "capo_acm.types.private_ca_revocation_reason.PrivateCaRevocationReason", ""
        )
    return out
