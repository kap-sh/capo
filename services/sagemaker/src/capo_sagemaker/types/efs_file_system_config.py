"""Generated from Smithy shape ``com.amazonaws.sagemaker#EFSFileSystemConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.file_system_id
    import capo_sagemaker.types.file_system_path


class EFSFileSystemConfig(TypedDict, closed=True):
    file_system_id: NotRequired["capo_sagemaker.types.file_system_id.FileSystemId"]
    """<p>The ID of your Amazon EFS file system.</p>"""
    file_system_path: NotRequired[
        "capo_sagemaker.types.file_system_path.FileSystemPath"
    ]
    """<p>The path to the file system directory that is accessible in Amazon SageMaker AI Studio. Permitted users can access only this directory and below.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EFSFileSystemConfig) -> dict:
    out: dict = {}
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "file_system_path" in value:
        out["FileSystemPath"] = value["file_system_path"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> EFSFileSystemConfig:
    out: EFSFileSystemConfig = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("FileSystemPath") is not None:
        out["file_system_path"] = data["FileSystemPath"]
    return out
