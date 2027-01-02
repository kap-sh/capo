"""Generated from Smithy shape ``com.amazonaws.pcs#HealthMonitoringRepairAction``."""

from typing import Literal, TypeAlias, cast

"""<p>The action that PCS takes when health monitoring finds a fault on an instance. Valid values:</p> <ul> <li> <p> <code>AUTO</code> – PCS chooses the repair action based on the fault.</p> </li> <li> <p> <code>REPLACE</code> – Replaces the instance after running jobs finish.</p> </li> <li> <p> <code>ISOLATE</code> – Stops new jobs on the instance and keeps the instance running until you investigate.</p> </li> <li> <p> <code>NONE</code> – Records the fault in Slurm and leaves the instance available for jobs.</p> </li> </ul>"""
HealthMonitoringRepairAction: TypeAlias = Literal[
    "AUTO",
    "REPLACE",
    "ISOLATE",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HealthMonitoringRepairAction) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> HealthMonitoringRepairAction:
    return cast(HealthMonitoringRepairAction, data)
