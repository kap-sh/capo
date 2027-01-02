"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuditMitigationActionsTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_actions_task_id


class DescribeAuditMitigationActionsTaskRequest(TypedDict, closed=True):
    task_id: "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    """<p>The unique identifier for the audit mitigation task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAuditMitigationActionsTaskRequest) -> dict:
    out: dict = {}
    return out
