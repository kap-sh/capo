"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeWorkingStorageOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_ids
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.long


class DescribeWorkingStorageOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    disk_ids: NotRequired["capo_storage_gateway.types.disk_ids.DiskIds"]
    """<p>An array of the gateway's local disk IDs that are configured as working storage. Each local disk ID is specified as a string (minimum length of 1 and maximum length of 300). If no local disks are configured as working storage, then the DiskIds array is empty.</p>"""
    working_storage_used_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The total working storage in bytes in use by the gateway. If no working storage is configured for the gateway, this field returns 0.</p>"""
    working_storage_allocated_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The total working storage in bytes allocated for the gateway. If no working storage is configured for the gateway, this field returns 0.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWorkingStorageOutput:
    out: DescribeWorkingStorageOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("DiskIds") is not None:
        import capo_storage_gateway.types.disk_ids

        out["disk_ids"] = capo_storage_gateway.types.disk_ids._deserialize_aws_json_1_1(
            data["DiskIds"]
        )
    if data.get("WorkingStorageUsedInBytes") is not None:
        out["working_storage_used_in_bytes"] = data["WorkingStorageUsedInBytes"]
    else:
        out["working_storage_used_in_bytes"] = 0
    if data.get("WorkingStorageAllocatedInBytes") is not None:
        out["working_storage_allocated_in_bytes"] = data[
            "WorkingStorageAllocatedInBytes"
        ]
    else:
        out["working_storage_allocated_in_bytes"] = 0
    return out
