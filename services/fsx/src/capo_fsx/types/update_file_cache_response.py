"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateFileCacheResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_cache


class UpdateFileCacheResponse(TypedDict, closed=True):
    file_cache: NotRequired["capo_fsx.types.file_cache.FileCache"]
    """<p>A description of the cache that was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateFileCacheResponse:
    out: UpdateFileCacheResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileCache") is not None:
        import capo_fsx.types.file_cache

        out["file_cache"] = capo_fsx.types.file_cache._deserialize_aws_json_1_1(
            data["FileCache"]
        )
    return out
