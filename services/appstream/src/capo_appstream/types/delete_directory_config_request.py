"""Generated from Smithy shape ``com.amazonaws.appstream#DeleteDirectoryConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.directory_name


class DeleteDirectoryConfigRequest(TypedDict, closed=True):
    directory_name: NotRequired["capo_appstream.types.directory_name.DirectoryName"]
    """<p>The name of the directory configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDirectoryConfigRequest) -> dict:
    out: dict = {}
    if "directory_name" in value:
        out["DirectoryName"] = value["directory_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteDirectoryConfigRequest) -> dict:
    out: dict = {}
    if "directory_name" in value:
        out["DirectoryName"] = value["directory_name"]
    return out
