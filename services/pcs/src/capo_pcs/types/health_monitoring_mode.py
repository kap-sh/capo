"""Generated from Smithy shape ``com.amazonaws.pcs#HealthMonitoringMode``."""

from typing import Literal, TypeAlias, cast

"""<p>The health monitoring mode. Valid values:</p> <ul> <li> <p> <code>NONE</code> – Turns off health monitoring. You can't specify <code>repairAction</code> with this mode.</p> </li> <li> <p> <code>STANDARD</code> – Continuously checks running instances for hardware and software faults.</p> </li> </ul>"""
HealthMonitoringMode: TypeAlias = Literal[
    "NONE",
    "STANDARD",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HealthMonitoringMode) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> HealthMonitoringMode:
    return cast(HealthMonitoringMode, data)
