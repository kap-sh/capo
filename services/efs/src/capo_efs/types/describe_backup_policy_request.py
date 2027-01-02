"""Generated from Smithy shape ``com.amazonaws.efs#DescribeBackupPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_id


class DescribeBackupPolicyRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>Specifies which EFS file system for which to retrieve the <code>BackupPolicy</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeBackupPolicyRequest) -> dict:
    out: dict = {}
    return out
