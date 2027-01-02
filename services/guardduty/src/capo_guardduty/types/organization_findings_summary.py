"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationFindingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type_counts
    import capo_guardduty.types.integer
    import capo_guardduty.types.severity_breakdown
    import capo_guardduty.types.time_window_groups


class OrganizationFindingsSummary(TypedDict, closed=True):
    total_findings: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The total number of findings across the organization.</p>"""
    severity_breakdown: NotRequired[
        "capo_guardduty.types.severity_breakdown.SeverityBreakdown"
    ]
    """<p>The number of findings at each severity level across the organization.</p>"""
    top_finding_types: NotRequired[
        "capo_guardduty.types.finding_type_counts.FindingTypeCounts"
    ]
    """<p>The finding types that have the most findings, with counts.</p>"""
    by_time_window: NotRequired[
        "capo_guardduty.types.time_window_groups.TimeWindowGroups"
    ]
    """<p>The number of findings in each time window.</p>"""
    total_account_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The total number of accounts in the organization.</p>"""
    affected_account_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The number of accounts that have findings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationFindingsSummary:
    out: OrganizationFindingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("totalFindings") is not None:
        out["total_findings"] = data["totalFindings"]
    if data.get("severityBreakdown") is not None:
        import capo_guardduty.types.severity_breakdown

        out["severity_breakdown"] = (
            capo_guardduty.types.severity_breakdown._deserialize_json(
                data["severityBreakdown"]
            )
        )
    if data.get("topFindingTypes") is not None:
        import capo_guardduty.types.finding_type_counts

        out["top_finding_types"] = (
            capo_guardduty.types.finding_type_counts._deserialize_json(
                data["topFindingTypes"]
            )
        )
    if data.get("byTimeWindow") is not None:
        import capo_guardduty.types.time_window_groups

        out["by_time_window"] = (
            capo_guardduty.types.time_window_groups._deserialize_json(
                data["byTimeWindow"]
            )
        )
    if data.get("totalAccountCount") is not None:
        out["total_account_count"] = data["totalAccountCount"]
    if data.get("affectedAccountCount") is not None:
        out["affected_account_count"] = data["affectedAccountCount"]
    return out
