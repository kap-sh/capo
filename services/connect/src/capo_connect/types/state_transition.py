"""Generated from Smithy shape ``com.amazonaws.connect#StateTransition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.participant_state
    import capo_connect.types.timestamp


class StateTransition(TypedDict, closed=True):
    state: NotRequired["capo_connect.types.participant_state.ParticipantState"]
    """<p>The state of the transition.</p>"""
    state_start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time when the state started in UTC time.</p>"""
    state_end_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The date and time when the state ended in UTC time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StateTransition:
    out: StateTransition = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_connect.types.participant_state

        out["state"] = capo_connect.types.participant_state._deserialize_json(
            data["State"]
        )
    if data.get("StateStartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["state_start_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StateStartTimestamp"]
        )
    if data.get("StateEndTimestamp") is not None:
        import capo_connect.types.timestamp

        out["state_end_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StateEndTimestamp"]
        )
    return out
