"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class SessionSummary(TypedDict, closed=True):
    session_id: "str"
    """The unique ID of the session."""
    created_at: NotRequired["datetime.datetime"]
    """The timestamp when the session was created."""
    last_activity_at: NotRequired["datetime.datetime"]
    """The timestamp of the most recent activity in the session."""
    session_name: NotRequired["str"]
    """The human-readable name of the session. Names under `/aws/` are reserved for service integrations."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SessionSummary:
    out: SessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["createdAt"]
            )
        )
    if data.get("lastActivityAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["last_activity_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["lastActivityAt"]
            )
        )
    if data.get("sessionName") is not None:
        out["session_name"] = data["sessionName"]
    return out
