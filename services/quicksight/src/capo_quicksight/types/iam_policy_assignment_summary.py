"""Generated from Smithy shape ``com.amazonaws.quicksight#IAMPolicyAssignmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.assignment_status
    import capo_quicksight.types.iam_policy_assignment_name


class IAMPolicyAssignmentSummary(TypedDict, closed=True):
    assignment_name: NotRequired[
        "capo_quicksight.types.iam_policy_assignment_name.IAMPolicyAssignmentName"
    ]
    """<p>Assignment name.</p>"""
    assignment_status: NotRequired[
        "capo_quicksight.types.assignment_status.AssignmentStatus"
    ]
    """<p>Assignment status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IAMPolicyAssignmentSummary:
    out: IAMPolicyAssignmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("AssignmentName") is not None:
        out["assignment_name"] = data["AssignmentName"]
    if data.get("AssignmentStatus") is not None:
        import capo_quicksight.types.assignment_status

        out["assignment_status"] = (
            capo_quicksight.types.assignment_status._deserialize_json(
                data["AssignmentStatus"]
            )
        )
    return out
