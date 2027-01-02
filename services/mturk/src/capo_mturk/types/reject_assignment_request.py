"""Generated from Smithy shape ``com.amazonaws.mturk#RejectAssignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.string


class RejectAssignmentRequest(TypedDict, closed=True):
    assignment_id: "capo_mturk.types.entity_id.EntityId"
    """<p> The ID of the assignment. The assignment must correspond to a HIT created by the Requester. </p>"""
    requester_feedback: "capo_mturk.types.string.String"
    """<p> A message for the Worker, which the Worker can see in the Status section of the web site. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RejectAssignmentRequest) -> dict:
    out: dict = {}
    out["AssignmentId"] = value["assignment_id"]
    out["RequesterFeedback"] = value["requester_feedback"]
    return out
