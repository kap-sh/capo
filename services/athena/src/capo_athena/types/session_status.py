"""Generated from Smithy shape ``com.amazonaws.athena#SessionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.date
    import capo_athena.types.description_string
    import capo_athena.types.session_state


class SessionStatus(TypedDict, closed=True):
    start_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The date and time that the session started.</p>"""
    last_modified_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The most recent date and time that the session was modified.</p>"""
    end_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The date and time that the session ended.</p>"""
    idle_since_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The date and time starting at which the session became idle. Can be empty if the session is not currently idle.</p>"""
    state: NotRequired["capo_athena.types.session_state.SessionState"]
    """<p>The state of the session. A description of each state follows.</p> <p> <code>CREATING</code> - The session is being started, including acquiring resources.</p> <p> <code>CREATED</code> - The session has been started.</p> <p> <code>IDLE</code> - The session is able to accept a calculation.</p> <p> <code>BUSY</code> - The session is processing another task and is unable to accept a calculation.</p> <p> <code>TERMINATING</code> - The session is in the process of shutting down.</p> <p> <code>TERMINATED</code> - The session and its resources are no longer running.</p> <p> <code>DEGRADED</code> - The session has no healthy coordinators.</p> <p> <code>FAILED</code> - Due to a failure, the session and its resources are no longer running.</p>"""
    state_change_reason: NotRequired[
        "capo_athena.types.description_string.DescriptionString"
    ]
    """<p>The reason for the session state change (for example, canceled because the session was terminated).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionStatus:
    out: SessionStatus = {}  # type: ignore[typeddict-item]
    if data.get("StartDateTime") is not None:
        import capo_athena.types.date

        out["start_date_time"] = capo_athena.types.date._deserialize_json(
            data["StartDateTime"]
        )
    if data.get("LastModifiedDateTime") is not None:
        import capo_athena.types.date

        out["last_modified_date_time"] = capo_athena.types.date._deserialize_json(
            data["LastModifiedDateTime"]
        )
    if data.get("EndDateTime") is not None:
        import capo_athena.types.date

        out["end_date_time"] = capo_athena.types.date._deserialize_json(
            data["EndDateTime"]
        )
    if data.get("IdleSinceDateTime") is not None:
        import capo_athena.types.date

        out["idle_since_date_time"] = capo_athena.types.date._deserialize_json(
            data["IdleSinceDateTime"]
        )
    if data.get("State") is not None:
        import capo_athena.types.session_state

        out["state"] = capo_athena.types.session_state._deserialize_json(data["State"])
    if data.get("StateChangeReason") is not None:
        out["state_change_reason"] = data["StateChangeReason"]
    return out
