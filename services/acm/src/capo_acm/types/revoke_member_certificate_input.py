"""Generated from Smithy shape ``com.amazonaws.acm#RevokeMemberCertificateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acm_revocation_reason
    import capo_acm.types.member_certificate_arn


class RevokeMemberCertificateInput(TypedDict, closed=True):
    certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the certificate to revoke."""
    revocation_reason: "capo_acm.types.acm_revocation_reason.AcmRevocationReason"
    """Why the certificate is revoked."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RevokeMemberCertificateInput) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    import capo_acm.types.acm_revocation_reason

    out["RevocationReason"] = (
        capo_acm.types.acm_revocation_reason.serialize_aws_json_1_1(
            value["revocation_reason"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> RevokeMemberCertificateInput:
    out: RevokeMemberCertificateInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    else:
        out["certificate_arn"] = ""
    if data.get("RevocationReason") is not None:
        import capo_acm.types.acm_revocation_reason

        out["revocation_reason"] = (
            capo_acm.types.acm_revocation_reason.deserialize_aws_json_1_1(
                data["RevocationReason"]
            )
        )
    else:
        import typing

        out["revocation_reason"] = typing.cast(
            "capo_acm.types.acm_revocation_reason.AcmRevocationReason", ""
        )
    return out
