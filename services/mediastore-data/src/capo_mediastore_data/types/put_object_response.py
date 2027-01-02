"""Generated from Smithy shape ``com.amazonaws.mediastoredata#PutObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore_data.types.e_tag
    import capo_mediastore_data.types.sha256_hash
    import capo_mediastore_data.types.storage_class


class PutObjectResponse(TypedDict, closed=True):
    content_sha256: NotRequired["capo_mediastore_data.types.sha256_hash.SHA256Hash"]
    """<p>The SHA256 digest of the object that is persisted.</p>"""
    e_tag: NotRequired["capo_mediastore_data.types.e_tag.ETag"]
    """<p>Unique identifier of the object in the container.</p>"""
    storage_class: NotRequired["capo_mediastore_data.types.storage_class.StorageClass"]
    """<p>The storage class where the object was persisted. The class should be “Temporal”.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutObjectResponse:
    out: PutObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContentSHA256") is not None:
        out["content_sha256"] = data["ContentSHA256"]
    if data.get("ETag") is not None:
        out["e_tag"] = data["ETag"]
    if data.get("StorageClass") is not None:
        import capo_mediastore_data.types.storage_class

        out["storage_class"] = (
            capo_mediastore_data.types.storage_class._deserialize_json(
                data["StorageClass"]
            )
        )
    return out
