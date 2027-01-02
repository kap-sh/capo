"""Generated from Smithy shape ``com.amazonaws.fsx#OpenZFSFileSystemIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.open_zfs_file_system_user_type
    import capo_fsx.types.open_zfs_posix_file_system_user


class OpenZFSFileSystemIdentity(TypedDict, closed=True):
    type: NotRequired[
        "capo_fsx.types.open_zfs_file_system_user_type.OpenZFSFileSystemUserType"
    ]
    """<p>Specifies the FSx for OpenZFS user identity type, accepts only <code>POSIX</code>.</p>"""
    posix_user: NotRequired[
        "capo_fsx.types.open_zfs_posix_file_system_user.OpenZFSPosixFileSystemUser"
    ]
    """<p>Specifies the UID and GIDs of the file system POSIX user.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpenZFSFileSystemIdentity) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_fsx.types.open_zfs_file_system_user_type

        out["Type"] = (
            capo_fsx.types.open_zfs_file_system_user_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "posix_user" in value:
        import capo_fsx.types.open_zfs_posix_file_system_user

        out["PosixUser"] = (
            capo_fsx.types.open_zfs_posix_file_system_user._serialize_aws_json_1_1(
                value["posix_user"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OpenZFSFileSystemIdentity:
    out: OpenZFSFileSystemIdentity = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_fsx.types.open_zfs_file_system_user_type

        out["type"] = (
            capo_fsx.types.open_zfs_file_system_user_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("PosixUser") is not None:
        import capo_fsx.types.open_zfs_posix_file_system_user

        out["posix_user"] = (
            capo_fsx.types.open_zfs_posix_file_system_user._deserialize_aws_json_1_1(
                data["PosixUser"]
            )
        )
    return out
