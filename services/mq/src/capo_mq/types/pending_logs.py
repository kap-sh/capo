"""Generated from Smithy shape ``com.amazonaws.mq#PendingLogs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean


class PendingLogs(TypedDict, closed=True):
    audit: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged.</p>"""
    general: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables general logging.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PendingLogs:
    out: PendingLogs = {}  # type: ignore[typeddict-item]
    if data.get("audit") is not None:
        out["audit"] = data["audit"]
    if data.get("general") is not None:
        out["general"] = data["general"]
    return out
