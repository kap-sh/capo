"""Generated from Smithy shape ``com.amazonaws.acm#RevokeMemberCertificateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.member_certificate_arn


class RevokeMemberCertificateOutput(TypedDict, closed=True):
    certificate_arn: NotRequired[
        "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    ]
    """The ARN of the revoked certificate, as ACM returns it."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RevokeMemberCertificateOutput) -> dict:
    out: dict = {}
    if "certificate_arn" in value:
        out["CertificateArn"] = value["certificate_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> RevokeMemberCertificateOutput:
    out: RevokeMemberCertificateOutput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    return out
