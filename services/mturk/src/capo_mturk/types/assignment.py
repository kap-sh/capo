"""Generated from Smithy shape ``com.amazonaws.mturk#Assignment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.assignment_status
    import capo_mturk.types.customer_id
    import capo_mturk.types.entity_id
    import capo_mturk.types.string
    import capo_mturk.types.timestamp


class Assignment(TypedDict, closed=True):
    assignment_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> A unique identifier for the assignment.</p>"""
    worker_id: NotRequired["capo_mturk.types.customer_id.CustomerId"]
    """<p> The ID of the Worker who accepted the HIT.</p>"""
    hit_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> The ID of the HIT.</p>"""
    assignment_status: NotRequired[
        "capo_mturk.types.assignment_status.AssignmentStatus"
    ]
    """<p> The status of the assignment.</p>"""
    auto_approval_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> If results have been submitted, AutoApprovalTime is the date and time the results of the assignment results are considered Approved automatically if they have not already been explicitly approved or rejected by the Requester. This value is derived from the auto-approval delay specified by the Requester in the HIT. This value is omitted from the assignment if the Worker has not yet submitted results.</p>"""
    accept_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> The date and time the Worker accepted the assignment.</p>"""
    submit_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> If the Worker has submitted results, SubmitTime is the date and time the assignment was submitted. This value is omitted from the assignment if the Worker has not yet submitted results.</p>"""
    approval_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> If the Worker has submitted results and the Requester has approved the results, ApprovalTime is the date and time the Requester approved the results. This value is omitted from the assignment if the Requester has not yet approved the results.</p>"""
    rejection_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> If the Worker has submitted results and the Requester has rejected the results, RejectionTime is the date and time the Requester rejected the results.</p>"""
    deadline: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> The date and time of the deadline for the assignment. This value is derived from the deadline specification for the HIT and the date and time the Worker accepted the HIT.</p>"""
    answer: NotRequired["capo_mturk.types.string.String"]
    """<p> The Worker's answers submitted for the HIT contained in a QuestionFormAnswers document, if the Worker provides an answer. If the Worker does not provide any answers, Answer may contain a QuestionFormAnswers document, or Answer may be empty.</p>"""
    requester_feedback: NotRequired["capo_mturk.types.string.String"]
    """<p> The feedback string included with the call to the ApproveAssignment operation or the RejectAssignment operation, if the Requester approved or rejected the assignment and specified feedback.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Assignment:
    out: Assignment = {}  # type: ignore[typeddict-item]
    if data.get("AssignmentId") is not None:
        out["assignment_id"] = data["AssignmentId"]
    if data.get("WorkerId") is not None:
        out["worker_id"] = data["WorkerId"]
    if data.get("HITId") is not None:
        out["hit_id"] = data["HITId"]
    if data.get("AssignmentStatus") is not None:
        import capo_mturk.types.assignment_status

        out["assignment_status"] = (
            capo_mturk.types.assignment_status._deserialize_aws_json_1_1(
                data["AssignmentStatus"]
            )
        )
    if data.get("AutoApprovalTime") is not None:
        import capo_mturk.types.timestamp

        out["auto_approval_time"] = (
            capo_mturk.types.timestamp._deserialize_aws_json_1_1(
                data["AutoApprovalTime"]
            )
        )
    if data.get("AcceptTime") is not None:
        import capo_mturk.types.timestamp

        out["accept_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["AcceptTime"]
        )
    if data.get("SubmitTime") is not None:
        import capo_mturk.types.timestamp

        out["submit_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["SubmitTime"]
        )
    if data.get("ApprovalTime") is not None:
        import capo_mturk.types.timestamp

        out["approval_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["ApprovalTime"]
        )
    if data.get("RejectionTime") is not None:
        import capo_mturk.types.timestamp

        out["rejection_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["RejectionTime"]
        )
    if data.get("Deadline") is not None:
        import capo_mturk.types.timestamp

        out["deadline"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["Deadline"]
        )
    if data.get("Answer") is not None:
        out["answer"] = data["Answer"]
    if data.get("RequesterFeedback") is not None:
        out["requester_feedback"] = data["RequesterFeedback"]
    return out
