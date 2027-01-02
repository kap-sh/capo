"""Generated from Smithy shape ``com.amazonaws.acm#UpdateMemberCertificateOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_options
    import capo_acm.types.member_certificate_arn


class UpdateMemberCertificateOptionsInput(TypedDict, closed=True):
    certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the certificate to update."""
    options: "capo_acm.types.acm_certificate_options.AcmCertificateOptions"
    """The options to set. Set at least one. An option you omit is not sent to ACM, so it is unchanged."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateMemberCertificateOptionsInput) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    import capo_acm.types.acm_certificate_options

    out["Options"] = capo_acm.types.acm_certificate_options._serialize_aws_json_1_1(
        value["options"]
    )
    return out
