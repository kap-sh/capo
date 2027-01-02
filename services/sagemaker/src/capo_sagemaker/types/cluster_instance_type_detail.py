"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterInstanceTypeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_instance_type
    import capo_sagemaker.types.cluster_non_negative_instance_count
    import capo_sagemaker.types.cluster_threads_per_core


class ClusterInstanceTypeDetail(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.cluster_instance_type.ClusterInstanceType"
    ]
    """<p>The instance type.</p>"""
    current_count: NotRequired[
        "capo_sagemaker.types.cluster_non_negative_instance_count.ClusterNonNegativeInstanceCount"
    ]
    """<p>The number of instances of this type currently running in the instance group.</p>"""
    threads_per_core: NotRequired[
        "capo_sagemaker.types.cluster_threads_per_core.ClusterThreadsPerCore"
    ]
    """<p>The number of threads per CPU core for this instance type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterInstanceTypeDetail:
    out: ClusterInstanceTypeDetail = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.cluster_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.cluster_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("CurrentCount") is not None:
        out["current_count"] = data["CurrentCount"]
    if data.get("ThreadsPerCore") is not None:
        out["threads_per_core"] = data["ThreadsPerCore"]
    return out
