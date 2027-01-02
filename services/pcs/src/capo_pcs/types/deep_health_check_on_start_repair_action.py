"""Generated from Smithy shape ``com.amazonaws.pcs#DeepHealthCheckOnStartRepairAction``."""

from typing import Literal, TypeAlias, cast

"""<p>The action that PCS takes when an instance fails the deep health check. Valid values:</p> <ul> <li> <p> <code>AUTO</code> – PCS chooses the repair action based on the fault.</p> </li> <li> <p> <code>REPLACE</code> – Replaces the instance before it accepts jobs.</p> </li> <li> <p> <code>ISOLATE</code> – Stops new jobs on the instance and keeps the instance running until you investigate.</p> </li> <li> <p> <code>NONE</code> – Records the fault in Slurm and leaves the instance available for jobs.</p> </li> </ul>"""
DeepHealthCheckOnStartRepairAction: TypeAlias = Literal[
    "AUTO",
    "REPLACE",
    "ISOLATE",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeepHealthCheckOnStartRepairAction) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DeepHealthCheckOnStartRepairAction:
    return cast(DeepHealthCheckOnStartRepairAction, data)
