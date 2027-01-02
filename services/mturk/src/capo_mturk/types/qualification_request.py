"""Generated from Smithy shape ``com.amazonaws.mturk#QualificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.customer_id
    import capo_mturk.types.entity_id
    import capo_mturk.types.string
    import capo_mturk.types.timestamp


class QualificationRequest(TypedDict, closed=True):
    qualification_request_id: NotRequired["capo_mturk.types.string.String"]
    """<p>The ID of the Qualification request, a unique identifier generated when the request was submitted. </p>"""
    qualification_type_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> The ID of the Qualification type the Worker is requesting, as returned by the CreateQualificationType operation. </p>"""
    worker_id: NotRequired["capo_mturk.types.customer_id.CustomerId"]
    """<p> The ID of the Worker requesting the Qualification.</p>"""
    test: NotRequired["capo_mturk.types.string.String"]
    """<p> The contents of the Qualification test that was presented to the Worker, if the type has a test and the Worker has submitted answers. This value is identical to the QuestionForm associated with the Qualification type at the time the Worker requests the Qualification.</p>"""
    answer: NotRequired["capo_mturk.types.string.String"]
    """<p> The Worker's answers for the Qualification type's test contained in a QuestionFormAnswers document, if the type has a test and the Worker has submitted answers. If the Worker does not provide any answers, Answer may be empty. </p>"""
    submit_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p>The date and time the Qualification request had a status of Submitted. This is either the time the Worker submitted answers for a Qualification test, or the time the Worker requested the Qualification if the Qualification type does not have a test. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QualificationRequest:
    out: QualificationRequest = {}  # type: ignore[typeddict-item]
    if data.get("QualificationRequestId") is not None:
        out["qualification_request_id"] = data["QualificationRequestId"]
    if data.get("QualificationTypeId") is not None:
        out["qualification_type_id"] = data["QualificationTypeId"]
    if data.get("WorkerId") is not None:
        out["worker_id"] = data["WorkerId"]
    if data.get("Test") is not None:
        out["test"] = data["Test"]
    if data.get("Answer") is not None:
        out["answer"] = data["Answer"]
    if data.get("SubmitTime") is not None:
        import capo_mturk.types.timestamp

        out["submit_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["SubmitTime"]
        )
    return out
