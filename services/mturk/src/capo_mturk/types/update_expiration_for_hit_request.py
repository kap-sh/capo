"""Generated from Smithy shape ``com.amazonaws.mturk#UpdateExpirationForHITRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.entity_id
    import capo_mturk.types.timestamp


class UpdateExpirationForHITRequest(TypedDict, closed=True):
    hit_id: "capo_mturk.types.entity_id.EntityId"
    """<p> The HIT to update. </p>"""
    expire_at: "capo_mturk.types.timestamp.Timestamp"
    """<p> The date and time at which you want the HIT to expire </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateExpirationForHITRequest) -> dict:
    out: dict = {}
    out["HITId"] = value["hit_id"]
    import capo_mturk.types.timestamp

    out["ExpireAt"] = capo_mturk.types.timestamp._serialize_aws_json_1_1(
        value["expire_at"]
    )
    return out
