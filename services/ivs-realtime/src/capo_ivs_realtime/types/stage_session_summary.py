"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#StageSessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.stage_session_id
    import capo_ivs_realtime.types.time


class StageSessionSummary(TypedDict, closed=True):
    session_id: NotRequired["capo_ivs_realtime.types.stage_session_id.StageSessionId"]
    """<p>ID of the session within the stage.</p>"""
    start_time: NotRequired["capo_ivs_realtime.types.time.Time"]
    """<p> ISO 8601 timestamp (returned as a string) when this stage session began.</p>"""
    end_time: NotRequired["capo_ivs_realtime.types.time.Time"]
    """<p>ISO 8601 timestamp (returned as a string) when the stage session ended. This is null if the stage is active.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StageSessionSummary:
    out: StageSessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("startTime") is not None:
        import capo_ivs_realtime.types.time

        out["start_time"] = capo_ivs_realtime.types.time._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_ivs_realtime.types.time

        out["end_time"] = capo_ivs_realtime.types.time._deserialize_json(
            data["endTime"]
        )
    return out
