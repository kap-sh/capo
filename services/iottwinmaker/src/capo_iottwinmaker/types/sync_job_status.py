"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SyncJobStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.error_details
    import capo_iottwinmaker.types.sync_job_state


class SyncJobStatus(TypedDict, closed=True):
    state: NotRequired["capo_iottwinmaker.types.sync_job_state.SyncJobState"]
    """<p>The SyncJob status state.</p>"""
    error: NotRequired["capo_iottwinmaker.types.error_details.ErrorDetails"]
    """<p>The SyncJob error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SyncJobStatus:
    out: SyncJobStatus = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("error") is not None:
        import capo_iottwinmaker.types.error_details

        out["error"] = capo_iottwinmaker.types.error_details._deserialize_json(
            data["error"]
        )
    return out
