"""Generated from Smithy shape ``com.amazonaws.iot#DescribeDetectMitigationActionsTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_actions_task_summary


class DescribeDetectMitigationActionsTaskResponse(TypedDict, closed=True):
    task_summary: NotRequired[
        "capo_iot.types.detect_mitigation_actions_task_summary.DetectMitigationActionsTaskSummary"
    ]
    """<p> The description of a task. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDetectMitigationActionsTaskResponse:
    out: DescribeDetectMitigationActionsTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskSummary") is not None:
        import capo_iot.types.detect_mitigation_actions_task_summary

        out["task_summary"] = (
            capo_iot.types.detect_mitigation_actions_task_summary._deserialize_json(
                data["taskSummary"]
            )
        )
    return out
