"""Generated from Smithy shape ``com.amazonaws.acm#RenewMemberCertificateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.member_certificate_arn


class RenewMemberCertificateInput(TypedDict, closed=True):
    certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the certificate to renew."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RenewMemberCertificateInput) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> RenewMemberCertificateInput:
    out: RenewMemberCertificateInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    else:
        out["certificate_arn"] = ""
    return out
