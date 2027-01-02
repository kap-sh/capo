"""Generated from Smithy shape ``com.amazonaws.ssm#NonCompliantSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_summary_count
    import capo_ssm.types.severity_summary


class NonCompliantSummary(TypedDict, closed=True):
    non_compliant_count: (
        "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    )
    """<p>The total number of compliance items that aren't compliant.</p>"""
    severity_summary: NotRequired["capo_ssm.types.severity_summary.SeveritySummary"]
    """<p>A summary of the non-compliance severity by compliance type</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NonCompliantSummary:
    out: NonCompliantSummary = {}  # type: ignore[typeddict-item]
    if data.get("NonCompliantCount") is not None:
        out["non_compliant_count"] = data["NonCompliantCount"]
    else:
        out["non_compliant_count"] = 0
    if data.get("SeveritySummary") is not None:
        import capo_ssm.types.severity_summary

        out["severity_summary"] = (
            capo_ssm.types.severity_summary._deserialize_aws_json_1_1(
                data["SeveritySummary"]
            )
        )
    return out
