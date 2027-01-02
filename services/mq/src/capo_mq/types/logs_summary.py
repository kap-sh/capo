"""Generated from Smithy shape ``com.amazonaws.mq#LogsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__boolean
    import capo_mq.types.__string
    import capo_mq.types.pending_logs


class LogsSummary(TypedDict, closed=True):
    audit: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged.</p>"""
    audit_log_group: NotRequired["capo_mq.types.__string.__string"]
    """<p>The location of the CloudWatch Logs log group where audit logs are sent.</p>"""
    general: NotRequired["capo_mq.types.__boolean.__boolean"]
    """<p>Enables general logging.</p>"""
    general_log_group: NotRequired["capo_mq.types.__string.__string"]
    """<p>The location of the CloudWatch Logs log group where general logs are sent.</p>"""
    pending: NotRequired["capo_mq.types.pending_logs.PendingLogs"]
    """<p>The list of information about logs pending to be deployed for the specified broker.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogsSummary:
    out: LogsSummary = {}  # type: ignore[typeddict-item]
    if data.get("audit") is not None:
        out["audit"] = data["audit"]
    if data.get("auditLogGroup") is not None:
        out["audit_log_group"] = data["auditLogGroup"]
    if data.get("general") is not None:
        out["general"] = data["general"]
    if data.get("generalLogGroup") is not None:
        out["general_log_group"] = data["generalLogGroup"]
    if data.get("pending") is not None:
        import capo_mq.types.pending_logs

        out["pending"] = capo_mq.types.pending_logs._deserialize_json(data["pending"])
    return out
