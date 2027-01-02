"""Generated from Smithy shape ``com.amazonaws.efs#FileSystemPolicyDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_id
    import capo_efs.types.policy


class FileSystemPolicyDescription(TypedDict, closed=True):
    file_system_id: NotRequired["capo_efs.types.file_system_id.FileSystemId"]
    """<p>Specifies the EFS file system to which the <code>FileSystemPolicy</code> applies.</p>"""
    policy: NotRequired["capo_efs.types.policy.Policy"]
    """<p>The JSON formatted <code>FileSystemPolicy</code> for the EFS file system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FileSystemPolicyDescription:
    out: FileSystemPolicyDescription = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
