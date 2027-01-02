"""Generated from Smithy shape ``com.amazonaws.rds#IssueDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.performance_issue_details


class IssueDetails(TypedDict, closed=True):
    performance_issue_details: NotRequired[
        "capo_rds.types.performance_issue_details.PerformanceIssueDetails"
    ]
    """<p>A detailed description of the issue when the recommendation category is <code>performance</code>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IssueDetails:
    out: IssueDetails = {}  # type: ignore[typeddict-item]
    child_performance_issue_details = el.find("PerformanceIssueDetails")
    if child_performance_issue_details is not None:
        import capo_rds.types.performance_issue_details

        out["performance_issue_details"] = (
            capo_rds.types.performance_issue_details._deserialize_query(
                child_performance_issue_details
            )
        )
    return out
