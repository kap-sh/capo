"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GetSyncJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.sync_source


class GetSyncJobRequest(TypedDict, closed=True):
    sync_source: "capo_iottwinmaker.types.sync_source.SyncSource"
    """<p>The sync source.</p> <note> <p>Currently the only supported syncSource is <code>SITEWISE </code>.</p> </note>"""
    workspace_id: NotRequired["capo_iottwinmaker.types.id.Id"]
    """<p>The workspace ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSyncJobRequest) -> dict:
    out: dict = {}
    return out
