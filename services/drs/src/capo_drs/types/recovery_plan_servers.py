"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryPlanServers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_plan_server

RecoveryPlanServers: TypeAlias = list[
    "capo_drs.types.recovery_plan_server.RecoveryPlanServer"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecoveryPlanServers) -> list:
    import capo_drs.types.recovery_plan_server

    out: list = []
    for item in value:
        out.append(capo_drs.types.recovery_plan_server._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RecoveryPlanServers:
    import capo_drs.types.recovery_plan_server

    out: RecoveryPlanServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.recovery_plan_server._deserialize_json(item))
    return out
