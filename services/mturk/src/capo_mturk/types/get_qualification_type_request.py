"""Generated from Smithy shape ``com.amazonaws.mturk#GetQualificationTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id


class GetQualificationTypeRequest(TypedDict, closed=True):
    qualification_type_id: "capo_mturk.types.entity_id.EntityId"
    """<p>The ID of the QualificationType.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetQualificationTypeRequest) -> dict:
    out: dict = {}
    out["QualificationTypeId"] = value["qualification_type_id"]
    return out
