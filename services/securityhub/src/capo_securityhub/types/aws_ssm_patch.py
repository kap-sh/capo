"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsSsmPatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ssm_compliance_summary


class AwsSsmPatch(TypedDict, closed=True):
    compliance_summary: NotRequired[
        "capo_securityhub.types.aws_ssm_compliance_summary.AwsSsmComplianceSummary"
    ]
    """<p>The compliance status details for the patch.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsSsmPatch) -> dict:
    out: dict = {}
    if "compliance_summary" in value:
        import capo_securityhub.types.aws_ssm_compliance_summary

        out["ComplianceSummary"] = (
            capo_securityhub.types.aws_ssm_compliance_summary._serialize_json(
                value["compliance_summary"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsSsmPatch:
    out: AwsSsmPatch = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceSummary") is not None:
        import capo_securityhub.types.aws_ssm_compliance_summary

        out["compliance_summary"] = (
            capo_securityhub.types.aws_ssm_compliance_summary._deserialize_json(
                data["ComplianceSummary"]
            )
        )
    return out
