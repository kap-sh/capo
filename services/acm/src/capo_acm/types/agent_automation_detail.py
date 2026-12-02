"""Generated from Smithy shape ``com.amazonaws.acm#AgentAutomationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_acm_certificate_arn


class AgentAutomationDetail(TypedDict, closed=True):
    certificate_arn: (
        "capo_acm.types.inventory_acm_certificate_arn.InventoryAcmCertificateArn"
    )
    """The ACM certificate ARN the provider keeps renewed."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentAutomationDetail) -> dict:
    out: dict = {}
    out["CertificateArn"] = value["certificate_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgentAutomationDetail:
    out: AgentAutomationDetail = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    else:
        out["certificate_arn"] = ""
    return out
