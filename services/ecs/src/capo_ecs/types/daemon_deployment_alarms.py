"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentAlarms``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment_rollback_monitors_status
    import capo_ecs.types.string_list


class DaemonDeploymentAlarms(TypedDict, closed=True):
    status: NotRequired[
        "capo_ecs.types.daemon_deployment_rollback_monitors_status.DaemonDeploymentRollbackMonitorsStatus"
    ]
    """<p>The status of the alarms check. Amazon ECS is not using alarms for daemon deployment failures when the status is <code>DISABLED</code>.</p>"""
    alarm_names: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The name of the CloudWatch alarms that determine when a daemon deployment failed.</p>"""
    triggered_alarm_names: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>One or more CloudWatch alarm names that have been triggered during the daemon deployment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonDeploymentAlarms:
    out: DaemonDeploymentAlarms = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_ecs.types.daemon_deployment_rollback_monitors_status

        out["status"] = (
            capo_ecs.types.daemon_deployment_rollback_monitors_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("alarmNames") is not None:
        import capo_ecs.types.string_list

        out["alarm_names"] = capo_ecs.types.string_list._deserialize_aws_json_1_1(
            data["alarmNames"]
        )
    if data.get("triggeredAlarmNames") is not None:
        import capo_ecs.types.string_list

        out["triggered_alarm_names"] = (
            capo_ecs.types.string_list._deserialize_aws_json_1_1(
                data["triggeredAlarmNames"]
            )
        )
    return out
