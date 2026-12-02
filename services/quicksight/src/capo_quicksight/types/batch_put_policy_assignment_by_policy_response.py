"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchPutPolicyAssignmentByPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.batch_put_policy_assignment_error_list
    import capo_quicksight.types.batch_put_policy_assignment_success_list
    import capo_quicksight.types.policy_arn


class BatchPutPolicyAssignmentByPolicyResponse(TypedDict, closed=True):
    policy_arn: "capo_quicksight.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy from the request.</p>"""
    success: "capo_quicksight.types.batch_put_policy_assignment_success_list.BatchPutPolicyAssignmentSuccessList"
    """<p>A list of principals that the policy was assigned to.</p>"""
    errors: "capo_quicksight.types.batch_put_policy_assignment_error_list.BatchPutPolicyAssignmentErrorList"
    """<p>A list of principals that the policy couldn't be assigned to, with the reason for each failure.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchPutPolicyAssignmentByPolicyResponse) -> dict:
    out: dict = {}
    out["PolicyArn"] = value["policy_arn"]
    import capo_quicksight.types.batch_put_policy_assignment_success_list

    out["Success"] = (
        capo_quicksight.types.batch_put_policy_assignment_success_list.serialize_json(
            value["success"]
        )
    )
    import capo_quicksight.types.batch_put_policy_assignment_error_list

    out["Errors"] = (
        capo_quicksight.types.batch_put_policy_assignment_error_list.serialize_json(
            value["errors"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchPutPolicyAssignmentByPolicyResponse:
    out: BatchPutPolicyAssignmentByPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("Success") is not None:
        import capo_quicksight.types.batch_put_policy_assignment_success_list

        out["success"] = (
            capo_quicksight.types.batch_put_policy_assignment_success_list.deserialize_json(
                data["Success"]
            )
        )
    else:
        out["success"] = []
    if data.get("Errors") is not None:
        import capo_quicksight.types.batch_put_policy_assignment_error_list

        out["errors"] = (
            capo_quicksight.types.batch_put_policy_assignment_error_list.deserialize_json(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
