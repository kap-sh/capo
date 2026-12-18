"""Generated from Smithy shape ``com.amazonaws.efs#DescribeFileSystemPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_id


class DescribeFileSystemPolicyRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>Specifies which EFS file system to retrieve the <code>FileSystemPolicy</code> for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeFileSystemPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeFileSystemPolicyRequest:
    out: DescribeFileSystemPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    else:
        out["file_system_id"] = ""
    return out
