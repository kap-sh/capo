"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DescribeAccountAssignmentCreationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.account_assignment_operation_status


class DescribeAccountAssignmentCreationStatusResponse(TypedDict, closed=True):
    account_assignment_creation_status: NotRequired[
        "capo_sso_admin.types.account_assignment_operation_status.AccountAssignmentOperationStatus"
    ]
    """<p>The status object for the account assignment creation operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeAccountAssignmentCreationStatusResponse:
    out: DescribeAccountAssignmentCreationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountAssignmentCreationStatus") is not None:
        import capo_sso_admin.types.account_assignment_operation_status

        out["account_assignment_creation_status"] = (
            capo_sso_admin.types.account_assignment_operation_status._deserialize_aws_json_1_1(
                data["AccountAssignmentCreationStatus"]
            )
        )
    return out
