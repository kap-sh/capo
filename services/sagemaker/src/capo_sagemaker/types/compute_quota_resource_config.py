"""Generated from Smithy shape ``com.amazonaws.sagemaker#ComputeQuotaResourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.accelerator_partition_config
    import capo_sagemaker.types.accelerators_amount
    import capo_sagemaker.types.cluster_instance_type
    import capo_sagemaker.types.instance_count
    import capo_sagemaker.types.memory_in_gi_b_amount
    import capo_sagemaker.types.v_cpu_amount


class ComputeQuotaResourceConfig(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.cluster_instance_type.ClusterInstanceType"
    ]
    """<p>The instance type of the instance group for the cluster.</p>"""
    count: NotRequired["capo_sagemaker.types.instance_count.InstanceCount"]
    """<p>The number of instances to add to the instance group of a SageMaker HyperPod cluster.</p>"""
    accelerators: NotRequired[
        "capo_sagemaker.types.accelerators_amount.AcceleratorsAmount"
    ]
    """<p>The number of accelerators to allocate. If you don't specify a value for vCPU and MemoryInGiB, SageMaker AI automatically allocates ratio-based values for those parameters based on the number of accelerators you provide. For example, if you allocate 16 out of 32 total accelerators, SageMaker AI uses the ratio of 0.5 and allocates values to vCPU and MemoryInGiB.</p>"""
    v_cpu: NotRequired["capo_sagemaker.types.v_cpu_amount.VCpuAmount"]
    """<p>The number of vCPU to allocate. If you specify a value only for vCPU, SageMaker AI automatically allocates ratio-based values for MemoryInGiB based on this vCPU parameter. For example, if you allocate 20 out of 40 total vCPU, SageMaker AI uses the ratio of 0.5 and allocates values to MemoryInGiB. Accelerators are set to 0.</p>"""
    memory_in_gi_b: NotRequired[
        "capo_sagemaker.types.memory_in_gi_b_amount.MemoryInGiBAmount"
    ]
    """<p>The amount of memory in GiB to allocate. If you specify a value only for this parameter, SageMaker AI automatically allocates a ratio-based value for vCPU based on this memory that you provide. For example, if you allocate 200 out of 400 total memory in GiB, SageMaker AI uses the ratio of 0.5 and allocates values to vCPU. Accelerators are set to 0.</p>"""
    accelerator_partition: NotRequired[
        "capo_sagemaker.types.accelerator_partition_config.AcceleratorPartitionConfig"
    ]
    """<p>The accelerator partition configuration for fractional GPU allocation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComputeQuotaResourceConfig) -> dict:
    out: dict = {}
    if "instance_type" in value:
        import capo_sagemaker.types.cluster_instance_type

        out["InstanceType"] = (
            capo_sagemaker.types.cluster_instance_type._serialize_aws_json_1_1(
                value["instance_type"]
            )
        )
    if "count" in value:
        out["Count"] = value["count"]
    if "accelerators" in value:
        out["Accelerators"] = value["accelerators"]
    if "v_cpu" in value:
        out["VCpu"] = (
            "NaN"
            if value["v_cpu"] != value["v_cpu"]
            else "Infinity"
            if value["v_cpu"] == float("inf")
            else "-Infinity"
            if value["v_cpu"] == float("-inf")
            else value["v_cpu"]
        )
    if "memory_in_gi_b" in value:
        out["MemoryInGiB"] = (
            "NaN"
            if value["memory_in_gi_b"] != value["memory_in_gi_b"]
            else "Infinity"
            if value["memory_in_gi_b"] == float("inf")
            else "-Infinity"
            if value["memory_in_gi_b"] == float("-inf")
            else value["memory_in_gi_b"]
        )
    if "accelerator_partition" in value:
        import capo_sagemaker.types.accelerator_partition_config

        out["AcceleratorPartition"] = (
            capo_sagemaker.types.accelerator_partition_config._serialize_aws_json_1_1(
                value["accelerator_partition"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ComputeQuotaResourceConfig:
    out: ComputeQuotaResourceConfig = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.cluster_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.cluster_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("Accelerators") is not None:
        out["accelerators"] = data["Accelerators"]
    if data.get("VCpu") is not None:
        out["v_cpu"] = float(data["VCpu"])
    if data.get("MemoryInGiB") is not None:
        out["memory_in_gi_b"] = float(data["MemoryInGiB"])
    if data.get("AcceleratorPartition") is not None:
        import capo_sagemaker.types.accelerator_partition_config

        out["accelerator_partition"] = (
            capo_sagemaker.types.accelerator_partition_config._deserialize_aws_json_1_1(
                data["AcceleratorPartition"]
            )
        )
    return out
