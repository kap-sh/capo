"""Generated from Smithy shape ``com.amazonaws.iot#DetectMitigationActionExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_action_execution

DetectMitigationActionExecutionList: TypeAlias = list[
    "capo_iot.types.detect_mitigation_action_execution.DetectMitigationActionExecution"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DetectMitigationActionExecutionList:
    import capo_iot.types.detect_mitigation_action_execution

    out: DetectMitigationActionExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.detect_mitigation_action_execution.deserialize_json(item)
        )
    return out
