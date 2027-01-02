"""Generated from Smithy shape ``com.amazonaws.omics#GetRunCacheResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.aws_account_id
    import capo_omics.types.cache_behavior
    import capo_omics.types.run_cache_arn
    import capo_omics.types.run_cache_id
    import capo_omics.types.run_cache_status
    import capo_omics.types.run_cache_timestamp
    import capo_omics.types.s3_uri_for_bucket_or_object
    import capo_omics.types.tag_map
    import capo_omics.types.user_custom_description
    import capo_omics.types.user_custom_name


class GetRunCacheResponse(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.run_cache_arn.RunCacheArn"]
    """<p>Unique resource identifier for the run cache.</p>"""
    cache_behavior: NotRequired["capo_omics.types.cache_behavior.CacheBehavior"]
    """<p>The default cache behavior for runs using this cache.</p>"""
    cache_bucket_owner_id: NotRequired["capo_omics.types.aws_account_id.AwsAccountId"]
    """<p>The identifier of the bucket owner.</p>"""
    cache_s3_uri: NotRequired[
        "capo_omics.types.s3_uri_for_bucket_or_object.S3UriForBucketOrObject"
    ]
    """<p>The S3 URI where the cache data is stored.</p>"""
    creation_time: NotRequired["capo_omics.types.run_cache_timestamp.RunCacheTimestamp"]
    """<p>Creation time of the run cache (an ISO 8601 formatted string).</p>"""
    description: NotRequired[
        "capo_omics.types.user_custom_description.UserCustomDescription"
    ]
    """<p>The run cache description.</p>"""
    id: NotRequired["capo_omics.types.run_cache_id.RunCacheId"]
    """<p>The run cache ID.</p>"""
    name: NotRequired["capo_omics.types.user_custom_name.UserCustomName"]
    """<p>The run cache name.</p>"""
    status: NotRequired["capo_omics.types.run_cache_status.RunCacheStatus"]
    """<p>The run cache status.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>The tags associated with the run cache.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRunCacheResponse:
    out: GetRunCacheResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("cacheBehavior") is not None:
        out["cache_behavior"] = data["cacheBehavior"]
    if data.get("cacheBucketOwnerId") is not None:
        out["cache_bucket_owner_id"] = data["cacheBucketOwnerId"]
    if data.get("cacheS3Uri") is not None:
        out["cache_s3_uri"] = data["cacheS3Uri"]
    if data.get("creationTime") is not None:
        import capo_omics.types.run_cache_timestamp

        out["creation_time"] = capo_omics.types.run_cache_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    return out
