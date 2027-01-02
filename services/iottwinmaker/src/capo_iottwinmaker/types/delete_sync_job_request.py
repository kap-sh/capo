"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DeleteSyncJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.sync_source


class DeleteSyncJobRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The workspace ID.</p>"""
    sync_source: "capo_iottwinmaker.types.sync_source.SyncSource"
    """<p>The sync source.</p> <note> <p>Currently the only supported syncSource is <code>SITEWISE </code>.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSyncJobRequest) -> dict:
    out: dict = {}
    return out
