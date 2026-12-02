"""Generated from Smithy shape ``com.amazonaws.acm#RestoreMemberCertificateAuthorityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.member_certificate_authority_arn


class RestoreMemberCertificateAuthorityInput(TypedDict, closed=True):
    certificate_authority_arn: (
        "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn"
    )
    """The ARN of the certificate authority to restore."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RestoreMemberCertificateAuthorityInput) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> RestoreMemberCertificateAuthorityInput:
    out: RestoreMemberCertificateAuthorityInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    return out
