"""Generated from Smithy shape ``com.amazonaws.mq#Logs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean


class Logs(TypedDict, closed=True):
    audit: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. Does not apply to RabbitMQ brokers.</p>"""
    general: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables general logging.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Logs) -> dict:
    out: dict = {}
    if "audit" in value:
        out["audit"] = value["audit"]
    if "general" in value:
        out["general"] = value["general"]
    return out


def _deserialize_json(data: dict) -> Logs:
    out: Logs = {}  # type: ignore[typeddict-item]
    if data.get("audit") is not None:
        out["audit"] = data["audit"]
    if data.get("general") is not None:
        out["general"] = data["general"]
    return out
