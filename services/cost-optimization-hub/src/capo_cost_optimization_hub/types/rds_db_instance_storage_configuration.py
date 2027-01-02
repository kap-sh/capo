"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RdsDbInstanceStorageConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class RdsDbInstanceStorageConfiguration(TypedDict, closed=True):
    storage_type: NotRequired["str"]
    """<p>The storage type to associate with the DB instance.</p>"""
    allocated_storage_in_gb: NotRequired["float"]
    """<p>The new amount of storage in GB to allocate for the DB instance.</p>"""
    iops: NotRequired["float"]
    """<p>The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for the DB instance.</p>"""
    storage_throughput: NotRequired["float"]
    """<p>The storage throughput for the DB instance.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RdsDbInstanceStorageConfiguration:
    out: RdsDbInstanceStorageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("storageType") is not None:
        out["storage_type"] = data["storageType"]
    if data.get("allocatedStorageInGb") is not None:
        out["allocated_storage_in_gb"] = float(data["allocatedStorageInGb"])
    if data.get("iops") is not None:
        out["iops"] = float(data["iops"])
    if data.get("storageThroughput") is not None:
        out["storage_throughput"] = float(data["storageThroughput"])
    return out
