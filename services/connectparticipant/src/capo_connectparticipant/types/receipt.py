"""Generated from Smithy shape ``com.amazonaws.connectparticipant#Receipt``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.instant
    import capo_connectparticipant.types.participant_id


class Receipt(TypedDict, closed=True):
    delivered_timestamp: NotRequired["capo_connectparticipant.types.instant.Instant"]
    """<p>The time when the message was delivered to the recipient.</p>"""
    read_timestamp: NotRequired["capo_connectparticipant.types.instant.Instant"]
    """<p>The time when the message was read by the recipient.</p>"""
    recipient_participant_id: NotRequired[
        "capo_connectparticipant.types.participant_id.ParticipantId"
    ]
    """<p>The identifier of the recipient of the message. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Receipt:
    out: Receipt = {}  # type: ignore[typeddict-item]
    if data.get("DeliveredTimestamp") is not None:
        out["delivered_timestamp"] = data["DeliveredTimestamp"]
    if data.get("ReadTimestamp") is not None:
        out["read_timestamp"] = data["ReadTimestamp"]
    if data.get("RecipientParticipantId") is not None:
        out["recipient_participant_id"] = data["RecipientParticipantId"]
    return out
