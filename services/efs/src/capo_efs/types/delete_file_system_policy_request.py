"""Generated from Smithy shape ``com.amazonaws.efs#DeleteFileSystemPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_id


class DeleteFileSystemPolicyRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>Specifies the EFS file system for which to delete the <code>FileSystemPolicy</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteFileSystemPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteFileSystemPolicyRequest:
    out: DeleteFileSystemPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    else:
        out["file_system_id"] = ""
    return out
