"""Generated from Smithy shape ``com.amazonaws.pcs#HealthMonitoring``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.health_monitoring_mode
    import capo_pcs.types.health_monitoring_repair_action


class HealthMonitoring(TypedDict, closed=True):
    mode: NotRequired["capo_pcs.types.health_monitoring_mode.HealthMonitoringMode"]
    """<p>The health monitoring mode. This value is required when you specify <code>healthMonitoring</code>. There is no default value. Valid values:</p> <ul> <li> <p> <code>NONE</code> – Turns off health monitoring. You can't specify <code>repairAction</code> with this mode.</p> </li> <li> <p> <code>STANDARD</code> – Continuously checks running instances for hardware and software faults.</p> </li> </ul>"""
    repair_action: NotRequired[
        "capo_pcs.types.health_monitoring_repair_action.HealthMonitoringRepairAction"
    ]
    """<p>The action that PCS takes when health monitoring finds a fault on an instance. You can't specify this value when <code>mode</code> is <code>NONE</code>. If you don't specify this value and <code>mode</code> isn't <code>NONE</code>, PCS uses <code>AUTO</code>. <code>GetComputeNodeGroup</code> doesn't return a <code>repairAction</code> that you didn't specify. Valid values:</p> <ul> <li> <p> <code>AUTO</code> – PCS chooses the repair action based on the fault.</p> </li> <li> <p> <code>REPLACE</code> – Replaces the instance after running jobs finish.</p> </li> <li> <p> <code>ISOLATE</code> – Stops new jobs on the instance and keeps the instance running until you investigate.</p> </li> <li> <p> <code>NONE</code> – Records the fault in Slurm and leaves the instance available for jobs.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HealthMonitoring) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_pcs.types.health_monitoring_mode

        out["mode"] = capo_pcs.types.health_monitoring_mode._serialize_aws_json_1_0(
            value["mode"]
        )
    if "repair_action" in value:
        import capo_pcs.types.health_monitoring_repair_action

        out["repairAction"] = (
            capo_pcs.types.health_monitoring_repair_action._serialize_aws_json_1_0(
                value["repair_action"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> HealthMonitoring:
    out: HealthMonitoring = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        import capo_pcs.types.health_monitoring_mode

        out["mode"] = capo_pcs.types.health_monitoring_mode._deserialize_aws_json_1_0(
            data["mode"]
        )
    if data.get("repairAction") is not None:
        import capo_pcs.types.health_monitoring_repair_action

        out["repair_action"] = (
            capo_pcs.types.health_monitoring_repair_action._deserialize_aws_json_1_0(
                data["repairAction"]
            )
        )
    return out
