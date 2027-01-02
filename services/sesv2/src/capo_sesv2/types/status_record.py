"""Generated from Smithy shape ``com.amazonaws.sesv2#StatusRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.sending_status
    import capo_sesv2.types.status_cause
    import capo_sesv2.types.timestamp


class StatusRecord(TypedDict, closed=True):
    status: NotRequired["capo_sesv2.types.sending_status.SendingStatus"]
    """<p>The current sending status. This can be one of the following:</p> <ul> <li> <p> <code>ENABLED</code> – Sending is allowed.</p> </li> <li> <p> <code>DISABLED</code> – Sending is prevented.</p> </li> <li> <p> <code>REINSTATED</code> – Sending is allowed even with active reputation findings.</p> </li> </ul>"""
    cause: NotRequired["capo_sesv2.types.status_cause.StatusCause"]
    """<p>A description of the reason for the current status, or null if no specific cause is available.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The timestamp when this status was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StatusRecord:
    out: StatusRecord = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sesv2.types.sending_status

        out["status"] = capo_sesv2.types.sending_status._deserialize_json(
            data["Status"]
        )
    if data.get("Cause") is not None:
        out["cause"] = data["Cause"]
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    return out
