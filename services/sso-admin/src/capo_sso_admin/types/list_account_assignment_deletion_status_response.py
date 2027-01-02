"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListAccountAssignmentDeletionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment_operation_status_list
    import capo_sso_admin.types.token


class ListAccountAssignmentDeletionStatusResponse(TypedDict, closed=True):
    account_assignments_deletion_status: NotRequired[
        "capo_sso_admin.types.account_assignment_operation_status_list.AccountAssignmentOperationStatusList"
    ]
    """<p>The status object for the account assignment deletion operation.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListAccountAssignmentDeletionStatusResponse:
    out: ListAccountAssignmentDeletionStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountAssignmentsDeletionStatus") is not None:
        import capo_sso_admin.types.account_assignment_operation_status_list

        out["account_assignments_deletion_status"] = (
            capo_sso_admin.types.account_assignment_operation_status_list._deserialize_aws_json_1_1(
                data["AccountAssignmentsDeletionStatus"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
