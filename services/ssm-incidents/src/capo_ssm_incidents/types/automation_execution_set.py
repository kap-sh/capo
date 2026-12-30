"""Generated from Smithy shape ``com.amazonaws.ssmincidents#AutomationExecutionSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.automation_execution

AutomationExecutionSet: TypeAlias = list[
    "capo_ssm_incidents.types.automation_execution.AutomationExecution"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AutomationExecutionSet:
    import capo_ssm_incidents.types.automation_execution

    out: AutomationExecutionSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.automation_execution.deserialize_json(item))
    return out
