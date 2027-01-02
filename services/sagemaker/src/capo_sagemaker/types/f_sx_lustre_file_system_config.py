"""Generated from Smithy shape ``com.amazonaws.sagemaker#FSxLustreFileSystemConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.file_system_id
    import capo_sagemaker.types.file_system_path


class FSxLustreFileSystemConfig(TypedDict, closed=True):
    file_system_id: NotRequired["capo_sagemaker.types.file_system_id.FileSystemId"]
    """<p>The globally unique, 17-digit, ID of the file system, assigned by Amazon FSx for Lustre.</p>"""
    file_system_path: NotRequired[
        "capo_sagemaker.types.file_system_path.FileSystemPath"
    ]
    """<p>The path to the file system directory that is accessible in Amazon SageMaker Studio. Permitted users can access only this directory and below.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FSxLustreFileSystemConfig) -> dict:
    out: dict = {}
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "file_system_path" in value:
        out["FileSystemPath"] = value["file_system_path"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> FSxLustreFileSystemConfig:
    out: FSxLustreFileSystemConfig = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("FileSystemPath") is not None:
        out["file_system_path"] = data["FileSystemPath"]
    return out
