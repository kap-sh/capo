"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TimeBasedTriggerInput``."""

from typing_extensions import TypedDict


class TimeBasedTriggerInput(TypedDict, closed=True):
    idle_session_timeout: "int"
    """<p>Idle session timeout (seconds) that triggers memory processing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeBasedTriggerInput) -> dict:
    out: dict = {}
    out["idleSessionTimeout"] = value.get("idle_session_timeout", 20)
    return out
