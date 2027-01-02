"""Generated from Smithy shape ``com.amazonaws.omics#RunCacheListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.cache_behavior
    import capo_omics.types.run_cache_arn
    import capo_omics.types.run_cache_id
    import capo_omics.types.run_cache_status
    import capo_omics.types.run_cache_timestamp
    import capo_omics.types.s3_uri_for_bucket_or_object
    import capo_omics.types.user_custom_name


class RunCacheListItem(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.run_cache_arn.RunCacheArn"]
    """<p>Unique resource identifier for the run cache.</p>"""
    cache_behavior: NotRequired["capo_omics.types.cache_behavior.CacheBehavior"]
    """<p>Default cache behavior for the run cache.</p>"""
    cache_s3_uri: NotRequired[
        "capo_omics.types.s3_uri_for_bucket_or_object.S3UriForBucketOrObject"
    ]
    """<p>The S3 uri for the run cache data.</p>"""
    creation_time: NotRequired["capo_omics.types.run_cache_timestamp.RunCacheTimestamp"]
    """<p>The time that this run cache was created (an ISO 8601 formatted string).</p>"""
    id: NotRequired["capo_omics.types.run_cache_id.RunCacheId"]
    """<p>The identifier for this run cache.</p>"""
    name: NotRequired["capo_omics.types.user_custom_name.UserCustomName"]
    """<p>The name of the run cache.</p>"""
    status: NotRequired["capo_omics.types.run_cache_status.RunCacheStatus"]
    """<p>The run cache status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RunCacheListItem:
    out: RunCacheListItem = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("cacheBehavior") is not None:
        out["cache_behavior"] = data["cacheBehavior"]
    if data.get("cacheS3Uri") is not None:
        out["cache_s3_uri"] = data["cacheS3Uri"]
    if data.get("creationTime") is not None:
        import capo_omics.types.run_cache_timestamp

        out["creation_time"] = capo_omics.types.run_cache_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
