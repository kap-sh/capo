"""Generated from Smithy shape ``com.amazonaws.batch#EksAttemptContainerDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.string


class EksAttemptContainerDetail(TypedDict, closed=True):
    name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of a container.</p>"""
    container_id: NotRequired["capo_batch.types.string.String"]
    """<p>The ID for the container.</p>"""
    exit_code: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The exit code returned for the job attempt. A non-zero exit code is considered failed.</p>"""
    reason: NotRequired["capo_batch.types.string.String"]
    """<p>A short (255 max characters) human-readable string to provide additional details for a running or stopped container.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EksAttemptContainerDetail:
    out: EksAttemptContainerDetail = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("containerID") is not None:
        out["container_id"] = data["containerID"]
    if data.get("exitCode") is not None:
        out["exit_code"] = data["exitCode"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
