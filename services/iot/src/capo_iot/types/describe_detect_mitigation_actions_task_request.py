"""Generated from Smithy shape ``com.amazonaws.iot#DescribeDetectMitigationActionsTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_actions_task_id


class DescribeDetectMitigationActionsTaskRequest(TypedDict, closed=True):
    task_id: "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    """<p> The unique identifier of the task. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeDetectMitigationActionsTaskRequest) -> dict:
    out: dict = {}
    return out
