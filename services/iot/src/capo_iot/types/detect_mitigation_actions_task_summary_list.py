"""Generated from Smithy shape ``com.amazonaws.iot#DetectMitigationActionsTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_actions_task_summary

DetectMitigationActionsTaskSummaryList: TypeAlias = list[
    "capo_iot.types.detect_mitigation_actions_task_summary.DetectMitigationActionsTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetectMitigationActionsTaskSummaryList:
    import capo_iot.types.detect_mitigation_actions_task_summary

    out: DetectMitigationActionsTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.detect_mitigation_actions_task_summary._deserialize_json(
                item
            )
        )
    return out
