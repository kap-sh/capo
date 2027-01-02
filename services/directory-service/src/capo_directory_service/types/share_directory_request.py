"""Generated from Smithy shape ``com.amazonaws.directoryservice#ShareDirectoryRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.notes
    import capo_directory_service.types.share_method
    import capo_directory_service.types.share_target


class ShareDirectoryRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>Identifier of the Managed Microsoft AD directory that you want to share with other Amazon Web Services accounts.</p>"""
    share_notes: NotRequired["capo_directory_service.types.notes.Notes"]
    """<p>A directory share request that is sent by the directory owner to the directory consumer. The request includes a typed message to help the directory consumer administrator determine whether to approve or reject the share invitation.</p>"""
    share_target: "capo_directory_service.types.share_target.ShareTarget"
    """<p>Identifier for the directory consumer account with whom the directory is to be shared.</p>"""
    share_method: "capo_directory_service.types.share_method.ShareMethod"
    """<p>The method used when sharing a directory to determine whether the directory should be shared within your Amazon Web Services organization (<code>ORGANIZATIONS</code>) or with any Amazon Web Services account by sending a directory sharing request (<code>HANDSHAKE</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ShareDirectoryRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "share_notes" in value:
        out["ShareNotes"] = value["share_notes"]
    import capo_directory_service.types.share_target

    out["ShareTarget"] = (
        capo_directory_service.types.share_target._serialize_aws_json_1_1(
            value["share_target"]
        )
    )
    import capo_directory_service.types.share_method

    out["ShareMethod"] = (
        capo_directory_service.types.share_method._serialize_aws_json_1_1(
            value["share_method"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ShareDirectoryRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "share_notes" in value:
        out["ShareNotes"] = value["share_notes"]
    import capo_directory_service.types.share_target

    out["ShareTarget"] = capo_directory_service.types.share_target._serialize_cbor(
        value["share_target"]
    )
    import capo_directory_service.types.share_method

    out["ShareMethod"] = capo_directory_service.types.share_method._serialize_cbor(
        value["share_method"]
    )
    return out


def _redact_sensitive(value: ShareDirectoryRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "share_notes" in value:
        out["share_notes"] = "*** Sensitive Data Redacted ***"
    return out
