"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeDirectoryDataAccessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id


class DescribeDirectoryDataAccessRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The directory identifier.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDirectoryDataAccessRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeDirectoryDataAccessRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    return out
