"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.finding_type_counts
    import capo_guardduty.types.integer
    import capo_guardduty.types.severity_breakdown
    import capo_guardduty.types.time_window_groups


class FindingsSummary(TypedDict, closed=True):
    total_findings: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The total number of findings.</p>"""
    severity_breakdown: NotRequired[
        "capo_guardduty.types.severity_breakdown.SeverityBreakdown"
    ]
    """<p>The number of findings at each severity level.</p>"""
    top_finding_types: NotRequired[
        "capo_guardduty.types.finding_type_counts.FindingTypeCounts"
    ]
    """<p>The finding types that have the most findings, with counts.</p>"""
    by_time_window: NotRequired[
        "capo_guardduty.types.time_window_groups.TimeWindowGroups"
    ]
    """<p>The number of findings in each time window.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingsSummary:
    out: FindingsSummary = {}  # type: ignore[typeddict-item]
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
    return out
