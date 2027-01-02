"""Generated from Smithy shape ``com.amazonaws.sagemaker#FileSystemConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.default_gid
    import capo_sagemaker.types.default_uid
    import capo_sagemaker.types.mount_path


class FileSystemConfig(TypedDict, closed=True):
    mount_path: NotRequired["capo_sagemaker.types.mount_path.MountPath"]
    """<p>The path within the image to mount the user's EFS home directory. The directory should be empty. If not specified, defaults to <i>/home/sagemaker-user</i>.</p>"""
    default_uid: NotRequired["capo_sagemaker.types.default_uid.DefaultUid"]
    """<p>The default POSIX user ID (UID). If not specified, defaults to <code>1000</code>.</p>"""
    default_gid: NotRequired["capo_sagemaker.types.default_gid.DefaultGid"]
    """<p>The default POSIX group ID (GID). If not specified, defaults to <code>100</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FileSystemConfig) -> dict:
    out: dict = {}
    if "mount_path" in value:
        out["MountPath"] = value["mount_path"]
    if "default_uid" in value:
        out["DefaultUid"] = value["default_uid"]
    if "default_gid" in value:
        out["DefaultGid"] = value["default_gid"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> FileSystemConfig:
    out: FileSystemConfig = {}  # type: ignore[typeddict-item]
    if data.get("MountPath") is not None:
        out["mount_path"] = data["MountPath"]
    if data.get("DefaultUid") is not None:
        out["default_uid"] = data["DefaultUid"]
    if data.get("DefaultGid") is not None:
        out["default_gid"] = data["DefaultGid"]
    return out
