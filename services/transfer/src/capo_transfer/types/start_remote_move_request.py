"""Generated from Smithy shape ``com.amazonaws.transfer#StartRemoteMoveRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.connector_id
    import capo_transfer.types.file_path


class StartRemoteMoveRequest(TypedDict, closed=True):
    connector_id: "capo_transfer.types.connector_id.ConnectorId"
    """<p>The unique identifier for the connector.</p>"""
    source_path: "capo_transfer.types.file_path.FilePath"
    """<p>The absolute path of the file or directory to move or rename. You can only specify one path per call to this operation.</p>"""
    target_path: "capo_transfer.types.file_path.FilePath"
    """<p>The absolute path for the target of the move/rename operation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartRemoteMoveRequest) -> dict:
    out: dict = {}
    out["ConnectorId"] = value["connector_id"]
    out["SourcePath"] = value["source_path"]
    out["TargetPath"] = value["target_path"]
    return out
