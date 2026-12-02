"""Generated from Smithy shape ``com.amazonaws.quicksight#GetPolicyAssignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.get_policy_assignment_response_policy_name_string
    import capo_quicksight.types.policy_arn
    import capo_quicksight.types.revision


class GetPolicyAssignmentResponse(TypedDict, closed=True):
    policy_arn: NotRequired["capo_quicksight.types.policy_arn.PolicyArn"]
    """<p>The ARN of the policy that the principal has. The response doesn't include this value if the principal has no policy of the requested type.</p>"""
    policy_name: NotRequired[
        "capo_quicksight.types.get_policy_assignment_response_policy_name_string.GetPolicyAssignmentResponsePolicyNameString"
    ]
    """<p>The display name of the assigned policy. This value is absent if the policy has no name or the name can't be retrieved.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the assignment was last updated.</p>"""
    revision: NotRequired["capo_quicksight.types.revision.Revision"]
    """<p>The current revision of the assignment. Pass this value in a later <code>PutPolicyAssignment</code> or <code>DeletePolicyAssignment</code> request to make sure that the assignment hasn't changed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPolicyAssignmentResponse) -> dict:
    out: dict = {}
    if "policy_arn" in value:
        out["PolicyArn"] = value["policy_arn"]
    if "policy_name" in value:
        out["PolicyName"] = value["policy_name"]
    if "updated_at" in value:
        import capo_quicksight.types._prelude.timestamp

        out["UpdatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    if "revision" in value:
        out["Revision"] = value["revision"]
    return out


def deserialize_json(data: dict) -> GetPolicyAssignmentResponse:
    out: GetPolicyAssignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    if data.get("UpdatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["updated_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
