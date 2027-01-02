"""Generated from Smithy shape ``com.amazonaws.mturk#ReviewResultDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.string


class ReviewResultDetail(TypedDict, closed=True):
    action_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> A unique identifier of the Review action result. </p>"""
    subject_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p>The HITID or AssignmentId about which this result was taken. Note that HIT-level Review Policies will often emit results about both the HIT itself and its Assignments, while Assignment-level review policies generally only emit results about the Assignment itself. </p>"""
    subject_type: NotRequired["capo_mturk.types.string.String"]
    """<p> The type of the object from the SubjectId field.</p>"""
    question_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> Specifies the QuestionId the result is describing. Depending on whether the TargetType is a HIT or Assignment this results could specify multiple values. If TargetType is HIT and QuestionId is absent, then the result describes results of the HIT, including the HIT agreement score. If ObjectType is Assignment and QuestionId is absent, then the result describes the Worker's performance on the HIT. </p>"""
    key: NotRequired["capo_mturk.types.string.String"]
    """<p> Key identifies the particular piece of reviewed information. </p>"""
    value: NotRequired["capo_mturk.types.string.String"]
    """<p> The values of Key provided by the review policies you have selected. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReviewResultDetail:
    out: ReviewResultDetail = {}  # type: ignore[typeddict-item]
    if data.get("ActionId") is not None:
        out["action_id"] = data["ActionId"]
    if data.get("SubjectId") is not None:
        out["subject_id"] = data["SubjectId"]
    if data.get("SubjectType") is not None:
        out["subject_type"] = data["SubjectType"]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
