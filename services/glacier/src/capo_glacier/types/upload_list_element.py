"""Generated from Smithy shape ``com.amazonaws.glacier#UploadListElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.long
    import capo_glacier.types.string


class UploadListElement(TypedDict, closed=True):
    multipart_upload_id: NotRequired["capo_glacier.types.string.string"]
    """<p>The ID of a multipart upload.</p>"""
    vault_arn: NotRequired["capo_glacier.types.string.string"]
    """<p>The Amazon Resource Name (ARN) of the vault that contains the archive.</p>"""
    archive_description: NotRequired["capo_glacier.types.string.string"]
    """<p>The description of the archive that was specified in the Initiate Multipart Upload request.</p>"""
    part_size_in_bytes: "capo_glacier.types.long.long"
    """<p>The part size, in bytes, specified in the Initiate Multipart Upload request. This is the size of all the parts in the upload except the last part, which may be smaller than this size.</p>"""
    creation_date: NotRequired["capo_glacier.types.string.string"]
    """<p>The UTC time at which the multipart upload was initiated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UploadListElement:
    out: UploadListElement = {}  # type: ignore[typeddict-item]
    if data.get("MultipartUploadId") is not None:
        out["multipart_upload_id"] = data["MultipartUploadId"]
    if data.get("VaultARN") is not None:
        out["vault_arn"] = data["VaultARN"]
    if data.get("ArchiveDescription") is not None:
        out["archive_description"] = data["ArchiveDescription"]
    if data.get("PartSizeInBytes") is not None:
        out["part_size_in_bytes"] = data["PartSizeInBytes"]
    else:
        out["part_size_in_bytes"] = 0
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    return out
