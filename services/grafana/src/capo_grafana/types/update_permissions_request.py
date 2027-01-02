"""Generated from Smithy shape ``com.amazonaws.grafana#UpdatePermissionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.update_instruction_batch
    import capo_grafana.types.workspace_id


class UpdatePermissionsRequest(TypedDict, closed=True):
    update_instruction_batch: (
        "capo_grafana.types.update_instruction_batch.UpdateInstructionBatch"
    )
    """<p>An array of structures that contain the permission updates to make.</p>"""
    workspace_id: "capo_grafana.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePermissionsRequest) -> dict:
    out: dict = {}
    import capo_grafana.types.update_instruction_batch

    out["updateInstructionBatch"] = (
        capo_grafana.types.update_instruction_batch._serialize_json(
            value["update_instruction_batch"]
        )
    )
    return out
