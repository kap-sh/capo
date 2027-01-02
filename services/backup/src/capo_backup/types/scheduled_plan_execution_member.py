"""Generated from Smithy shape ``com.amazonaws.backup#ScheduledPlanExecutionMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.rule_execution_type
    import capo_backup.types.string
    import capo_backup.types.timestamp


class ScheduledPlanExecutionMember(TypedDict, closed=True):
    execution_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The timestamp when the backup is scheduled to run, in Unix format and Coordinated Universal Time (UTC). The value is accurate to milliseconds.</p>"""
    rule_id: NotRequired["capo_backup.types.string.string"]
    """<p>The unique identifier of the backup rule that will execute at the scheduled time.</p>"""
    rule_execution_type: NotRequired[
        "capo_backup.types.rule_execution_type.RuleExecutionType"
    ]
    """<p>The type of backup rule execution. Valid values are <code>CONTINUOUS</code> (point-in-time recovery), <code>SNAPSHOTS</code> (snapshot backups), or <code>CONTINUOUS_AND_SNAPSHOTS</code> (both types combined).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduledPlanExecutionMember:
    out: ScheduledPlanExecutionMember = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionTime") is not None:
        import capo_backup.types.timestamp

        out["execution_time"] = capo_backup.types.timestamp._deserialize_json(
            data["ExecutionTime"]
        )
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    if data.get("RuleExecutionType") is not None:
        import capo_backup.types.rule_execution_type

        out["rule_execution_type"] = (
            capo_backup.types.rule_execution_type._deserialize_json(
                data["RuleExecutionType"]
            )
        )
    return out
