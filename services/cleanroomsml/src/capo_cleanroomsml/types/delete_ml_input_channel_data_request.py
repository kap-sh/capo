"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#DeleteMLInputChannelDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.ml_input_channel_arn
    import capo_cleanroomsml.types.uuid


class DeleteMLInputChannelDataRequest(TypedDict, closed=True):
    ml_input_channel_arn: (
        "capo_cleanroomsml.types.ml_input_channel_arn.MLInputChannelArn"
    )
    """<p>The Amazon Resource Name (ARN) of the ML input channel that you want to delete.</p>"""
    membership_identifier: "capo_cleanroomsml.types.uuid.UUID"
    """<p>The membership ID of the membership that contains the ML input channel you want to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMLInputChannelDataRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMLInputChannelDataRequest:
    out: DeleteMLInputChannelDataRequest = {}  # type: ignore[typeddict-item]
    if data.get("mlInputChannelArn") is not None:
        out["ml_input_channel_arn"] = data["mlInputChannelArn"]
    else:
        out["ml_input_channel_arn"] = ""
    if data.get("membershipIdentifier") is not None:
        out["membership_identifier"] = data["membershipIdentifier"]
    else:
        out["membership_identifier"] = ""
    return out
