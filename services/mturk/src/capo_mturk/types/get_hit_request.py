"""Generated from Smithy shape ``com.amazonaws.mturk#GetHITRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id


class GetHITRequest(TypedDict, closed=True):
    hit_id: "capo_mturk.types.entity_id.EntityId"
    """<p>The ID of the HIT to be retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetHITRequest) -> dict:
    out: dict = {}
    out["HITId"] = value["hit_id"]
    return out
