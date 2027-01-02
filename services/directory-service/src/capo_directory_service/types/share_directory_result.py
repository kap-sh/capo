"""Generated from Smithy shape ``com.amazonaws.directoryservice#ShareDirectoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id


class ShareDirectoryResult(TypedDict, closed=True):
    shared_directory_id: NotRequired[
        "capo_directory_service.types.directory_id.DirectoryId"
    ]
    """<p>Identifier of the directory that is stored in the directory consumer account that is shared from the specified directory (<code>DirectoryId</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ShareDirectoryResult:
    out: ShareDirectoryResult = {}  # type: ignore[typeddict-item]
    if data.get("SharedDirectoryId") is not None:
        out["shared_directory_id"] = data["SharedDirectoryId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ShareDirectoryResult:
    out: ShareDirectoryResult = {}  # type: ignore[typeddict-item]
    if data.get("SharedDirectoryId") is not None:
        out["shared_directory_id"] = data["SharedDirectoryId"]
    return out
