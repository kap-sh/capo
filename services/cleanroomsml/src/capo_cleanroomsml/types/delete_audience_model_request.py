"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#DeleteAudienceModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_model_arn


class DeleteAudienceModelRequest(TypedDict, closed=True):
    audience_model_arn: "capo_cleanroomsml.types.audience_model_arn.AudienceModelArn"
    """<p>The Amazon Resource Name (ARN) of the audience model that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAudienceModelRequest) -> dict:
    out: dict = {}
    return out
