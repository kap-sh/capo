"""Generated from Smithy shape ``com.amazonaws.mturk#GetFileUploadURLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.string


class GetFileUploadURLRequest(TypedDict, closed=True):
    assignment_id: "capo_mturk.types.entity_id.EntityId"
    """<p>The ID of the assignment that contains the question with a FileUploadAnswer.</p>"""
    question_identifier: "capo_mturk.types.string.String"
    """<p>The identifier of the question with a FileUploadAnswer, as specified in the QuestionForm of the HIT.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetFileUploadURLRequest) -> dict:
    out: dict = {}
    out["AssignmentId"] = value["assignment_id"]
    out["QuestionIdentifier"] = value["question_identifier"]
    return out
