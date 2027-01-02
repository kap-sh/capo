"""Generated from Smithy shape ``com.amazonaws.directoryservice#UnshareDirectoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.unshare_target


class UnshareDirectoryRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>The identifier of the Managed Microsoft AD directory that you want to stop sharing.</p>"""
    unshare_target: "capo_directory_service.types.unshare_target.UnshareTarget"
    """<p>Identifier for the directory consumer account with whom the directory has to be unshared.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UnshareDirectoryRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.unshare_target

    out["UnshareTarget"] = (
        capo_directory_service.types.unshare_target._serialize_aws_json_1_1(
            value["unshare_target"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UnshareDirectoryRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    import capo_directory_service.types.unshare_target

    out["UnshareTarget"] = capo_directory_service.types.unshare_target._serialize_cbor(
        value["unshare_target"]
    )
    return out
