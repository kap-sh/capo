"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#GetParticipantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.participant


class GetParticipantResponse(TypedDict, closed=True):
    participant: NotRequired["capo_ivs_realtime.types.participant.Participant"]
    """<p>The participant that is returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetParticipantResponse:
    out: GetParticipantResponse = {}  # type: ignore[typeddict-item]
    if data.get("participant") is not None:
        import capo_ivs_realtime.types.participant

        out["participant"] = capo_ivs_realtime.types.participant._deserialize_json(
            data["participant"]
        )
    return out
