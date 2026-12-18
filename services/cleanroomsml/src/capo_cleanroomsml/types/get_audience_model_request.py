"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#GetAudienceModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_model_arn


class GetAudienceModelRequest(TypedDict, closed=True):
    audience_model_arn: "capo_cleanroomsml.types.audience_model_arn.AudienceModelArn"
    """<p>The Amazon Resource Name (ARN) of the audience model that you are interested in.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAudienceModelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAudienceModelRequest:
    out: GetAudienceModelRequest = {}  # type: ignore[typeddict-item]
    if data.get("audienceModelArn") is not None:
        out["audience_model_arn"] = data["audienceModelArn"]
    else:
        out["audience_model_arn"] = ""
    return out
