"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#DeleteStageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.stage_arn


class DeleteStageRequest(TypedDict, closed=True):
    arn: "capo_ivs_realtime.types.stage_arn.StageArn"
    """<p>ARN of the stage to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteStageRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
