"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateArnPredicate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_arn_match
    import capo_acm.types.member_certificate_arn


class AcmCertificateArnPredicate(TypedDict, closed=True):
    value: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the ACM certificate."""
    match: "capo_acm.types.acm_certificate_arn_match.AcmCertificateArnMatch"
    """Which of the ACM certificate's certificates to match."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateArnPredicate) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    import capo_acm.types.acm_certificate_arn_match

    out["Match"] = capo_acm.types.acm_certificate_arn_match.serialize_aws_json_1_1(
        value["match"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AcmCertificateArnPredicate:
    out: AcmCertificateArnPredicate = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Match") is not None:
        import capo_acm.types.acm_certificate_arn_match

        out["match"] = (
            capo_acm.types.acm_certificate_arn_match.deserialize_aws_json_1_1(
                data["Match"]
            )
        )
    else:
        import typing

        out["match"] = typing.cast(
            "capo_acm.types.acm_certificate_arn_match.AcmCertificateArnMatch", ""
        )
    return out
