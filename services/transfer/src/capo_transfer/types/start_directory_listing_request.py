"""Generated from Smithy shape ``com.amazonaws.transfer#StartDirectoryListingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.connector_id
    import capo_transfer.types.file_path
    import capo_transfer.types.max_items


class StartDirectoryListingRequest(TypedDict, closed=True):
    connector_id: "capo_transfer.types.connector_id.ConnectorId"
    """<p>The unique identifier for the connector.</p>"""
    remote_directory_path: "capo_transfer.types.file_path.FilePath"
    """<p>Specifies the directory on the remote SFTP server for which you want to list its contents.</p>"""
    max_items: NotRequired["capo_transfer.types.max_items.MaxItems"]
    """<p>An optional parameter where you can specify the maximum number of file/directory names to retrieve. The default value is 1,000.</p>"""
    output_directory_path: "capo_transfer.types.file_path.FilePath"
    """<p>Specifies the path (bucket and prefix) in Amazon S3 storage to store the results of the directory listing.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartDirectoryListingRequest) -> dict:
    out: dict = {}
    out["ConnectorId"] = value["connector_id"]
    out["RemoteDirectoryPath"] = value["remote_directory_path"]
    if "max_items" in value:
        out["MaxItems"] = value["max_items"]
    out["OutputDirectoryPath"] = value["output_directory_path"]
    return out
