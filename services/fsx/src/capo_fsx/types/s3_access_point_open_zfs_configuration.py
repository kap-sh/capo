"""Generated from Smithy shape ``com.amazonaws.fsx#S3AccessPointOpenZFSConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.open_zfs_file_system_identity
    import capo_fsx.types.volume_id


class S3AccessPointOpenZFSConfiguration(TypedDict, closed=True):
    volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the FSx for OpenZFS volume that the S3 access point is attached to.</p>"""
    file_system_identity: NotRequired[
        "capo_fsx.types.open_zfs_file_system_identity.OpenZFSFileSystemIdentity"
    ]
    """<p>The file system identity used to authorize file access requests made using the S3 access point.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> S3AccessPointOpenZFSConfiguration:
    out: S3AccessPointOpenZFSConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    if data.get("FileSystemIdentity") is not None:
        import capo_fsx.types.open_zfs_file_system_identity

        out["file_system_identity"] = (
            capo_fsx.types.open_zfs_file_system_identity._deserialize_aws_json_1_1(
                data["FileSystemIdentity"]
            )
        )
    return out
