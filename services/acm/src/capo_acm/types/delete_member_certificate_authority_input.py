"""Generated from Smithy shape ``com.amazonaws.acm#DeleteMemberCertificateAuthorityInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.member_certificate_authority_arn


class DeleteMemberCertificateAuthorityInput(TypedDict, closed=True):
    certificate_authority_arn: (
        "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn"
    )
    """The ARN of the certificate authority to delete."""
    permanent_deletion_time_in_days: NotRequired["int"]
    """How many days the deleted certificate authority can be restored, 7 to 30. If you omit it, AWS Private Certificate Authority (AWS Private CA) applies its default; see DeleteCertificateAuthority in the AWS Private CA API Reference."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteMemberCertificateAuthorityInput) -> dict:
    out: dict = {}
    out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "permanent_deletion_time_in_days" in value:
        out["PermanentDeletionTimeInDays"] = value["permanent_deletion_time_in_days"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteMemberCertificateAuthorityInput:
    out: DeleteMemberCertificateAuthorityInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    else:
        out["certificate_authority_arn"] = ""
    if data.get("PermanentDeletionTimeInDays") is not None:
        out["permanent_deletion_time_in_days"] = data["PermanentDeletionTimeInDays"]
    return out
