"""Generated from Smithy shape ``com.amazonaws.mturk#ListAssignmentsForHITResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.assignment_list
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token


class ListAssignmentsForHITResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The number of assignments on the page in the filtered results list, equivalent to the number of assignments returned by this call.</p>"""
    assignments: NotRequired["capo_mturk.types.assignment_list.AssignmentList"]
    """<p> The collection of Assignment data structures returned by this call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAssignmentsForHITResponse:
    out: ListAssignmentsForHITResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("Assignments") is not None:
        import capo_mturk.types.assignment_list

        out["assignments"] = capo_mturk.types.assignment_list._deserialize_aws_json_1_1(
            data["Assignments"]
        )
    return out
