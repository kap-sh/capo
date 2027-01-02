"""Generated from Smithy shape ``com.amazonaws.directoryservice#AcceptSharedDirectoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id


class AcceptSharedDirectoryRequest(TypedDict, closed=True):
    shared_directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>Identifier of the shared directory in the directory consumer account. This identifier is different for each directory owner account. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcceptSharedDirectoryRequest) -> dict:
    out: dict = {}
    out["SharedDirectoryId"] = value["shared_directory_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptSharedDirectoryRequest) -> dict:
    out: dict = {}
    out["SharedDirectoryId"] = value["shared_directory_id"]
    return out
