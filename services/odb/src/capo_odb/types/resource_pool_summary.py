"""Generated from Smithy shape ``com.amazonaws.odb#ResourcePoolSummary``."""

from typing_extensions import NotRequired, TypedDict


class ResourcePoolSummary(TypedDict, closed=True):
    is_disabled: NotRequired["bool"]
    """<p>Indicates whether the resource pool is disabled.</p>"""
    pool_size: NotRequired["int"]
    """<p>The number of Autonomous Databases that the resource pool can contain.</p>"""
    pool_storage_size_in_t_bs: NotRequired["int"]
    """<p>The total storage size of the resource pool, in terabytes (TB).</p>"""
    available_storage_capacity_in_t_bs: NotRequired["float"]
    """<p>The available storage capacity in the resource pool, in TB.</p>"""
    total_compute_capacity: NotRequired["int"]
    """<p>The total compute capacity of the resource pool.</p>"""
    available_compute_capacity: NotRequired["int"]
    """<p>The available compute capacity in the resource pool.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourcePoolSummary) -> dict:
    out: dict = {}
    if "is_disabled" in value:
        out["isDisabled"] = value["is_disabled"]
    if "pool_size" in value:
        out["poolSize"] = value["pool_size"]
    if "pool_storage_size_in_t_bs" in value:
        out["poolStorageSizeInTBs"] = value["pool_storage_size_in_t_bs"]
    if "available_storage_capacity_in_t_bs" in value:
        out["availableStorageCapacityInTBs"] = (
            "NaN"
            if value["available_storage_capacity_in_t_bs"]
            != value["available_storage_capacity_in_t_bs"]
            else "Infinity"
            if value["available_storage_capacity_in_t_bs"] == float("inf")
            else "-Infinity"
            if value["available_storage_capacity_in_t_bs"] == float("-inf")
            else value["available_storage_capacity_in_t_bs"]
        )
    if "total_compute_capacity" in value:
        out["totalComputeCapacity"] = value["total_compute_capacity"]
    if "available_compute_capacity" in value:
        out["availableComputeCapacity"] = value["available_compute_capacity"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> ResourcePoolSummary:
    out: ResourcePoolSummary = {}  # type: ignore[typeddict-item]
    if data.get("isDisabled") is not None:
        out["is_disabled"] = data["isDisabled"]
    if data.get("poolSize") is not None:
        out["pool_size"] = data["poolSize"]
    if data.get("poolStorageSizeInTBs") is not None:
        out["pool_storage_size_in_t_bs"] = data["poolStorageSizeInTBs"]
    if data.get("availableStorageCapacityInTBs") is not None:
        out["available_storage_capacity_in_t_bs"] = float(
            data["availableStorageCapacityInTBs"]
        )
    if data.get("totalComputeCapacity") is not None:
        out["total_compute_capacity"] = data["totalComputeCapacity"]
    if data.get("availableComputeCapacity") is not None:
        out["available_compute_capacity"] = data["availableComputeCapacity"]
    return out
