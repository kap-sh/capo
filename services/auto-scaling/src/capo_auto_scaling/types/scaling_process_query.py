"""Generated from Smithy shape ``com.amazonaws.autoscaling#ScalingProcessQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.process_names
    import capo_auto_scaling.types.xml_string_max_len255


class ScalingProcessQuery(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    scaling_processes: NotRequired["capo_auto_scaling.types.process_names.ProcessNames"]
    """<p>One or more of the following processes:</p> <ul> <li> <p> <code>Launch</code> </p> </li> <li> <p> <code>Terminate</code> </p> </li> <li> <p> <code>AddToLoadBalancer</code> </p> </li> <li> <p> <code>AlarmNotification</code> </p> </li> <li> <p> <code>AZRebalance</code> </p> </li> <li> <p> <code>HealthCheck</code> </p> </li> <li> <p> <code>InstanceRefresh</code> </p> </li> <li> <p> <code>ReplaceUnhealthy</code> </p> </li> <li> <p> <code>ScheduledActions</code> </p> </li> </ul> <p>If you omit this property, all processes are specified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScalingProcessQuery, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "scaling_processes" in value:
        import capo_auto_scaling.types.process_names

        capo_auto_scaling.types.process_names._serialize_query(
            value["scaling_processes"], pairs, f"{key_prefix}ScalingProcesses"
        )
