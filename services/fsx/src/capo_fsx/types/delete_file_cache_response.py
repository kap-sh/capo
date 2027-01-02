"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteFileCacheResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_cache_id
    import capo_fsx.types.file_cache_lifecycle


class DeleteFileCacheResponse(TypedDict, closed=True):
    file_cache_id: NotRequired["capo_fsx.types.file_cache_id.FileCacheId"]
    """<p>The ID of the cache that's being deleted.</p>"""
    lifecycle: NotRequired["capo_fsx.types.file_cache_lifecycle.FileCacheLifecycle"]
    """<p>The cache lifecycle for the deletion request. If the <code>DeleteFileCache</code> operation is successful, this status is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFileCacheResponse:
    out: DeleteFileCacheResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileCacheId") is not None:
        out["file_cache_id"] = data["FileCacheId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.file_cache_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.file_cache_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
