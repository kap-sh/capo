"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeletePolicyAssignmentByPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.batch_delete_policy_assignment_error_list
    import capo_quicksight.types.batch_delete_policy_assignment_success_list
    import capo_quicksight.types.policy_arn


class BatchDeletePolicyAssignmentByPolicyResponse(TypedDict, closed=True):
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy from the request.</p>"""
    success: "capo_quicksight.types.batch_delete_policy_assignment_success_list.BatchDeletePolicyAssignmentSuccessList"
    """<p>A list of principals that no longer have the policy.</p>"""
    errors: "capo_quicksight.types.batch_delete_policy_assignment_error_list.BatchDeletePolicyAssignmentErrorList"
    """<p>A list of principals that the operation couldn't remove the policy from, with the reason for each failure.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchDeletePolicyAssignmentByPolicyResponse) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    import capo_quicksight.types.batch_delete_policy_assignment_success_list

    out["Success"] = (
        capo_quicksight.types.batch_delete_policy_assignment_success_list.serialize_json(
            value["success"]
        )
    )
    import capo_quicksight.types.batch_delete_policy_assignment_error_list

    out["Errors"] = (
        capo_quicksight.types.batch_delete_policy_assignment_error_list.serialize_json(
            value["errors"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchDeletePolicyAssignmentByPolicyResponse:
    out: BatchDeletePolicyAssignmentByPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("Success") is not None:
        import capo_quicksight.types.batch_delete_policy_assignment_success_list

        out["success"] = (
            capo_quicksight.types.batch_delete_policy_assignment_success_list.deserialize_json(
                data["Success"]
            )
        )
    else:
        out["success"] = []
    if data.get("Errors") is not None:
        import capo_quicksight.types.batch_delete_policy_assignment_error_list

        out["errors"] = (
            capo_quicksight.types.batch_delete_policy_assignment_error_list.deserialize_json(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
