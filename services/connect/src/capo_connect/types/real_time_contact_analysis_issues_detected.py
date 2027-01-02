"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisIssuesDetected``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_issue_detected

RealTimeContactAnalysisIssuesDetected: TypeAlias = list[
    "capo_connect.types.real_time_contact_analysis_issue_detected.RealTimeContactAnalysisIssueDetected"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RealTimeContactAnalysisIssuesDetected:
    import capo_connect.types.real_time_contact_analysis_issue_detected

    out: RealTimeContactAnalysisIssuesDetected = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.real_time_contact_analysis_issue_detected._deserialize_json(
                item
            )
        )
    return out
