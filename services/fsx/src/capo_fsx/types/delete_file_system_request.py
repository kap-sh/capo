"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileSystemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.delete_file_system_lustre_configuration
    import capo_fsx.types.delete_file_system_open_zfs_configuration
    import capo_fsx.types.delete_file_system_windows_configuration
    import capo_fsx.types.file_system_id


class DeleteFileSystemRequest(TypedDict, closed=True):
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The ID of the file system that you want to delete.</p>"""
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    """<p>A string of up to 63 ASCII characters that Amazon FSx uses to ensure idempotent deletion. This token is automatically filled on your behalf when using the Command Line Interface (CLI) or an Amazon Web Services SDK.</p>"""
    windows_configuration: NotRequired[
        "capo_fsx.types.delete_file_system_windows_configuration.DeleteFileSystemWindowsConfiguration"
    ]
    lustre_configuration: NotRequired[
        "capo_fsx.types.delete_file_system_lustre_configuration.DeleteFileSystemLustreConfiguration"
    ]
    open_zfs_configuration: NotRequired[
        "capo_fsx.types.delete_file_system_open_zfs_configuration.DeleteFileSystemOpenZFSConfiguration"
    ]
    """<p>The configuration object for the OpenZFS file system used in the <code>DeleteFileSystem</code> operation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFileSystemRequest) -> dict:
    out: dict = {}
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "windows_configuration" in value:
        import capo_fsx.types.delete_file_system_windows_configuration

        out["WindowsConfiguration"] = (
            capo_fsx.types.delete_file_system_windows_configuration._serialize_aws_json_1_1(
                value["windows_configuration"]
            )
        )
    if "lustre_configuration" in value:
        import capo_fsx.types.delete_file_system_lustre_configuration

        out["LustreConfiguration"] = (
            capo_fsx.types.delete_file_system_lustre_configuration._serialize_aws_json_1_1(
                value["lustre_configuration"]
            )
        )
    if "open_zfs_configuration" in value:
        import capo_fsx.types.delete_file_system_open_zfs_configuration

        out["OpenZFSConfiguration"] = (
            capo_fsx.types.delete_file_system_open_zfs_configuration._serialize_aws_json_1_1(
                value["open_zfs_configuration"]
            )
        )
    return out
