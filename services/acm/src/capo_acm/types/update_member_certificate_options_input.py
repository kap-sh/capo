"""Generated from Smithy shape ``com.amazonaws.acm#UpdateMemberCertificateOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_options
    import capo_acm.types.member_certificate_arn


class UpdateMemberCertificateOptionsInput(TypedDict, closed=True):
    certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the certificate to update."""
    options: "capo_acm.types.acm_certificate_options.AcmCertificateOptions"
    """The options to set. Set at least one. An option you omit is not sent to ACM, so it is unchanged."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateMemberCertificateOptionsInput) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    import capo_acm.types.acm_certificate_options

    out["Options"] = capo_acm.types.acm_certificate_options.serialize_aws_json_1_1(
        value["options"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateMemberCertificateOptionsInput:
    out: UpdateMemberCertificateOptionsInput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    else:
        out["certificate_arn"] = ""
    if data.get("Options") is not None:
        import capo_acm.types.acm_certificate_options

        out["options"] = (
            capo_acm.types.acm_certificate_options.deserialize_aws_json_1_1(
                data["Options"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateMemberCertificateOptionsInput.options required"
        )
    return out
