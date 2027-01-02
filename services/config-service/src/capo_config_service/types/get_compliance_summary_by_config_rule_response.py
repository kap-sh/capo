"""Generated from Smithy shape ``com.amazonaws.configservice#GetComplianceSummaryByConfigRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_summary


class GetComplianceSummaryByConfigRuleResponse(TypedDict, closed=True):
    compliance_summary: NotRequired[
        "capo_config_service.types.compliance_summary.ComplianceSummary"
    ]
    """<p>The number of Config rules that are compliant and the number that are noncompliant, up to a maximum of 25 for each.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetComplianceSummaryByConfigRuleResponse:
    out: GetComplianceSummaryByConfigRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceSummary") is not None:
        import capo_config_service.types.compliance_summary

        out["compliance_summary"] = (
            capo_config_service.types.compliance_summary._deserialize_aws_json_1_1(
                data["ComplianceSummary"]
            )
        )
    return out
