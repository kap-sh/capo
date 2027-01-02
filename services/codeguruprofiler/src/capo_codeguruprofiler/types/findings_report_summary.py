"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#FindingsReportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.findings_report_id
    import capo_codeguruprofiler.types.timestamp


class FindingsReportSummary(TypedDict, closed=True):
    id: NotRequired["capo_codeguruprofiler.types.findings_report_id.FindingsReportId"]
    """<p>The universally unique identifier (UUID) of the recommendation report.</p>"""
    profiling_group_name: NotRequired["str"]
    """<p>The name of the profiling group that is associated with the analysis data.</p>"""
    profile_start_time: NotRequired["capo_codeguruprofiler.types.timestamp.Timestamp"]
    """<p>The start time of the profile the analysis data is about. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC.</p>"""
    profile_end_time: NotRequired["capo_codeguruprofiler.types.timestamp.Timestamp"]
    """<p> The end time of the period during which the metric is flagged as anomalous. This is specified using the ISO 8601 format. For example, 2020-06-01T13:15:02.001Z represents 1 millisecond past June 1, 2020 1:15:02 PM UTC. </p>"""
    total_number_of_findings: NotRequired["int"]
    """<p>The total number of different recommendations that were found by the analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingsReportSummary:
    out: FindingsReportSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("profilingGroupName") is not None:
        out["profiling_group_name"] = data["profilingGroupName"]
    if data.get("profileStartTime") is not None:
        import capo_codeguruprofiler.types.timestamp

        out["profile_start_time"] = (
            capo_codeguruprofiler.types.timestamp._deserialize_json(
                data["profileStartTime"]
            )
        )
    if data.get("profileEndTime") is not None:
        import capo_codeguruprofiler.types.timestamp

        out["profile_end_time"] = (
            capo_codeguruprofiler.types.timestamp._deserialize_json(
                data["profileEndTime"]
            )
        )
    if data.get("totalNumberOfFindings") is not None:
        out["total_number_of_findings"] = data["totalNumberOfFindings"]
    return out
