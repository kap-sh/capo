"""Generated from Smithy shape ``com.amazonaws.ssm#SeveritySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_summary_count


class SeveritySummary(TypedDict, closed=True):
    critical_count: "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    """<p>The total number of resources or compliance items that have a severity level of <code>Critical</code>. Critical severity is determined by the organization that published the compliance items.</p>"""
    high_count: "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    """<p>The total number of resources or compliance items that have a severity level of high. High severity is determined by the organization that published the compliance items.</p>"""
    medium_count: "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    """<p>The total number of resources or compliance items that have a severity level of medium. Medium severity is determined by the organization that published the compliance items.</p>"""
    low_count: "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    """<p>The total number of resources or compliance items that have a severity level of low. Low severity is determined by the organization that published the compliance items.</p>"""
    informational_count: (
        "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    )
    """<p>The total number of resources or compliance items that have a severity level of informational. Informational severity is determined by the organization that published the compliance items.</p>"""
    unspecified_count: "capo_ssm.types.compliance_summary_count.ComplianceSummaryCount"
    """<p>The total number of resources or compliance items that have a severity level of unspecified. Unspecified severity is determined by the organization that published the compliance items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SeveritySummary:
    out: SeveritySummary = {}  # type: ignore[typeddict-item]
    if data.get("CriticalCount") is not None:
        out["critical_count"] = data["CriticalCount"]
    else:
        out["critical_count"] = 0
    if data.get("HighCount") is not None:
        out["high_count"] = data["HighCount"]
    else:
        out["high_count"] = 0
    if data.get("MediumCount") is not None:
        out["medium_count"] = data["MediumCount"]
    else:
        out["medium_count"] = 0
    if data.get("LowCount") is not None:
        out["low_count"] = data["LowCount"]
    else:
        out["low_count"] = 0
    if data.get("InformationalCount") is not None:
        out["informational_count"] = data["InformationalCount"]
    else:
        out["informational_count"] = 0
    if data.get("UnspecifiedCount") is not None:
        out["unspecified_count"] = data["UnspecifiedCount"]
    else:
        out["unspecified_count"] = 0
    return out
