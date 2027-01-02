"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeUploadBufferOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_ids
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.long


class DescribeUploadBufferOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    disk_ids: NotRequired["capo_storage_gateway.types.disk_ids.DiskIds"]
    """<p>An array of the gateway's local disk IDs that are configured as working storage. Each local disk ID is specified as a string (minimum length of 1 and maximum length of 300). If no local disks are configured as working storage, then the DiskIds array is empty.</p>"""
    upload_buffer_used_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The total number of bytes being used in the gateway's upload buffer.</p>"""
    upload_buffer_allocated_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The total number of bytes allocated in the gateway's as upload buffer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUploadBufferOutput:
    out: DescribeUploadBufferOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("DiskIds") is not None:
        import capo_storage_gateway.types.disk_ids

        out["disk_ids"] = capo_storage_gateway.types.disk_ids._deserialize_aws_json_1_1(
            data["DiskIds"]
        )
    if data.get("UploadBufferUsedInBytes") is not None:
        out["upload_buffer_used_in_bytes"] = data["UploadBufferUsedInBytes"]
    else:
        out["upload_buffer_used_in_bytes"] = 0
    if data.get("UploadBufferAllocatedInBytes") is not None:
        out["upload_buffer_allocated_in_bytes"] = data["UploadBufferAllocatedInBytes"]
    else:
        out["upload_buffer_allocated_in_bytes"] = 0
    return out
