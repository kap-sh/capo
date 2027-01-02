"""Generated from Smithy shape ``com.amazonaws.redshift#CreateScheduledActionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.scheduled_action_type
    import capo_redshift.types.string
    import capo_redshift.types.t_stamp


class CreateScheduledActionMessage(TypedDict, closed=True):
    scheduled_action_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the scheduled action. The name must be unique within an account. For more information about this parameter, see <a>ScheduledAction</a>. </p>"""
    target_action: NotRequired[
        "capo_redshift.types.scheduled_action_type.ScheduledActionType"
    ]
    """<p>A JSON format string of the Amazon Redshift API operation with input parameters. For more information about this parameter, see <a>ScheduledAction</a>. </p>"""
    schedule: NotRequired["capo_redshift.types.string.String"]
    """<p>The schedule in <code>at( )</code> or <code>cron( )</code> format. For more information about this parameter, see <a>ScheduledAction</a>.</p>"""
    iam_role: NotRequired["capo_redshift.types.string.String"]
    """<p>The IAM role to assume to run the target action. For more information about this parameter, see <a>ScheduledAction</a>. </p>"""
    scheduled_action_description: NotRequired["capo_redshift.types.string.String"]
    """<p>The description of the scheduled action. </p>"""
    start_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The start time in UTC of the scheduled action. Before this time, the scheduled action does not trigger. For more information about this parameter, see <a>ScheduledAction</a>.</p>"""
    end_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The end time in UTC of the scheduled action. After this time, the scheduled action does not trigger. For more information about this parameter, see <a>ScheduledAction</a>. </p>"""
    enable: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>If true, the schedule is enabled. If false, the scheduled action does not trigger. For more information about <code>state</code> of the scheduled action, see <a>ScheduledAction</a>. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateScheduledActionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "scheduled_action_name" in value:
        pairs.append(
            (f"{key_prefix}ScheduledActionName", str(value["scheduled_action_name"]))
        )
    if "target_action" in value:
        import capo_redshift.types.scheduled_action_type

        capo_redshift.types.scheduled_action_type._serialize_query(
            value["target_action"], pairs, f"{key_prefix}TargetAction"
        )
    if "schedule" in value:
        pairs.append((f"{key_prefix}Schedule", str(value["schedule"])))
    if "iam_role" in value:
        pairs.append((f"{key_prefix}IamRole", str(value["iam_role"])))
    if "scheduled_action_description" in value:
        pairs.append(
            (
                f"{key_prefix}ScheduledActionDescription",
                str(value["scheduled_action_description"]),
            )
        )
    if "start_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "enable" in value:
        pairs.append((f"{key_prefix}Enable", "true" if value["enable"] else "false"))
