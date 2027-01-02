"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisSegmentIssues``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_issues_detected


class RealTimeContactAnalysisSegmentIssues(TypedDict, closed=True):
    issues_detected: "capo_connect.types.real_time_contact_analysis_issues_detected.RealTimeContactAnalysisIssuesDetected"
    """<p>List of the issues detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RealTimeContactAnalysisSegmentIssues:
    out: RealTimeContactAnalysisSegmentIssues = {}  # type: ignore[typeddict-item]
    if data.get("IssuesDetected") is not None:
        import capo_connect.types.real_time_contact_analysis_issues_detected

        out["issues_detected"] = (
            capo_connect.types.real_time_contact_analysis_issues_detected._deserialize_json(
                data["IssuesDetected"]
            )
        )
    else:
        out["issues_detected"] = []
    return out
