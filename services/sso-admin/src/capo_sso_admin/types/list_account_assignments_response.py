"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListAccountAssignmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment_list
    import capo_sso_admin.types.token


class ListAccountAssignmentsResponse(TypedDict, closed=True):
    account_assignments: NotRequired[
        "capo_sso_admin.types.account_assignment_list.AccountAssignmentList"
    ]
    """<p>The list of assignments that match the input Amazon Web Services account and permission set.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAccountAssignmentsResponse:
    out: ListAccountAssignmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountAssignments") is not None:
        import capo_sso_admin.types.account_assignment_list

        out["account_assignments"] = (
            capo_sso_admin.types.account_assignment_list._deserialize_aws_json_1_1(
                data["AccountAssignments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
