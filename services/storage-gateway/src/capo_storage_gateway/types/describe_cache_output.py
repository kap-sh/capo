"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeCacheOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_ids
    import capo_storage_gateway.types.double
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.long


class DescribeCacheOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    disk_ids: NotRequired["capo_storage_gateway.types.disk_ids.DiskIds"]
    """<p>An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the <a>ListLocalDisks</a> API.</p>"""
    cache_allocated_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The amount of cache in bytes allocated to a gateway.</p>"""
    cache_used_percentage: "capo_storage_gateway.types.double.double"
    """<p>Percent use of the gateway's cache storage. This metric applies only to the gateway-cached volume setup. The sample is taken at the end of the reporting period.</p>"""
    cache_dirty_percentage: "capo_storage_gateway.types.double.double"
    """<p>The file share's contribution to the overall percentage of the gateway's cache that has not been persisted to Amazon Web Services. The sample is taken at the end of the reporting period.</p>"""
    cache_hit_percentage: "capo_storage_gateway.types.double.double"
    """<p>Percent of application read operations from the file shares that are served from cache. The sample is taken at the end of the reporting period.</p>"""
    cache_miss_percentage: "capo_storage_gateway.types.double.double"
    """<p>Percent of application read operations from the file shares that are not served from cache. The sample is taken at the end of the reporting period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCacheOutput:
    out: DescribeCacheOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("DiskIds") is not None:
        import capo_storage_gateway.types.disk_ids

        out["disk_ids"] = capo_storage_gateway.types.disk_ids._deserialize_aws_json_1_1(
            data["DiskIds"]
        )
    if data.get("CacheAllocatedInBytes") is not None:
        out["cache_allocated_in_bytes"] = data["CacheAllocatedInBytes"]
    else:
        out["cache_allocated_in_bytes"] = 0
    if data.get("CacheUsedPercentage") is not None:
        out["cache_used_percentage"] = float(data["CacheUsedPercentage"])
    else:
        out["cache_used_percentage"] = 0
    if data.get("CacheDirtyPercentage") is not None:
        out["cache_dirty_percentage"] = float(data["CacheDirtyPercentage"])
    else:
        out["cache_dirty_percentage"] = 0
    if data.get("CacheHitPercentage") is not None:
        out["cache_hit_percentage"] = float(data["CacheHitPercentage"])
    else:
        out["cache_hit_percentage"] = 0
    if data.get("CacheMissPercentage") is not None:
        out["cache_miss_percentage"] = float(data["CacheMissPercentage"])
    else:
        out["cache_miss_percentage"] = 0
    return out
