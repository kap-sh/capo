"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListAccountAssignmentsForPrincipalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment_list_for_principal
    import capo_sso_admin.types.token


class ListAccountAssignmentsForPrincipalResponse(TypedDict, closed=True):
    account_assignments: NotRequired[
        "capo_sso_admin.types.account_assignment_list_for_principal.AccountAssignmentListForPrincipal"
    ]
    """<p>An array list of the account assignments for the principal.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>If present, this value indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. This indicates that this is the last page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAccountAssignmentsForPrincipalResponse:
    out: ListAccountAssignmentsForPrincipalResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountAssignments") is not None:
        import capo_sso_admin.types.account_assignment_list_for_principal

        out["account_assignments"] = (
            capo_sso_admin.types.account_assignment_list_for_principal._deserialize_aws_json_1_1(
                data["AccountAssignments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
