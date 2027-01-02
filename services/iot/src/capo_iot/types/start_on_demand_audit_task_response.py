"""Generated from Smithy shape ``com.amazonaws.iot#StartOnDemandAuditTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_task_id


class StartOnDemandAuditTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_iot.types.audit_task_id.AuditTaskId"]
    """<p>The ID of the on-demand audit you started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartOnDemandAuditTaskResponse:
    out: StartOnDemandAuditTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out
