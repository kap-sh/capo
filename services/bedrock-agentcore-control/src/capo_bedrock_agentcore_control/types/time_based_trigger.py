"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TimeBasedTrigger``."""

from typing_extensions import NotRequired, TypedDict


class TimeBasedTrigger(TypedDict, closed=True):
    idle_session_timeout: NotRequired["int"]
    """<p>Idle session timeout (seconds) that triggers memory processing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimeBasedTrigger:
    out: TimeBasedTrigger = {}  # type: ignore[typeddict-item]
    if data.get("idleSessionTimeout") is not None:
        out["idle_session_timeout"] = data["idleSessionTimeout"]
    return out
