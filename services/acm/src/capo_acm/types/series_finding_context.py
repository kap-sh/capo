"""Generated from Smithy shape ``com.amazonaws.acm#SeriesFindingContext``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.account_id
    import capo_acm.types.member_certificate_arn
    import capo_acm.types.region


class SeriesFindingContext(TypedDict, closed=True):
    certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn"
    """The ARN of the ACM certificate."""
    account_id: "capo_acm.types.account_id.AccountId"
    """The account that holds the ACM certificate."""
    region: "capo_acm.types.region.Region"
    """The Region of the ACM certificate."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SeriesFindingContext) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    out["AccountId"] = value["account_id"]
    out["Region"] = value["region"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SeriesFindingContext:
    out: SeriesFindingContext = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    else:
        out["certificate_arn"] = ""
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    return out
