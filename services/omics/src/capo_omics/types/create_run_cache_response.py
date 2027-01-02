"""Generated from Smithy shape ``com.amazonaws.omics#CreateRunCacheResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_cache_arn
    import capo_omics.types.run_cache_id
    import capo_omics.types.run_cache_status
    import capo_omics.types.tag_map


class CreateRunCacheResponse(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.run_cache_arn.RunCacheArn"]
    """<p>Unique resource identifier for the run cache.</p>"""
    id: NotRequired["capo_omics.types.run_cache_id.RunCacheId"]
    """<p>Identifier for the run cache.</p>"""
    status: NotRequired["capo_omics.types.run_cache_status.RunCacheStatus"]
    """<p>Run cache status.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>The tags associated with this run cache.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRunCacheResponse:
    out: CreateRunCacheResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    return out
