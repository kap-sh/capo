"""Generated from Smithy shape ``com.amazonaws.sagemaker#AddClusterNodeSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.batch_add_increment_count
    import capo_sagemaker.types.cluster_availability_zones
    import capo_sagemaker.types.cluster_instance_group_name
    import capo_sagemaker.types.cluster_instance_types


class AddClusterNodeSpecification(TypedDict, closed=True):
    instance_group_name: (
        "capo_sagemaker.types.cluster_instance_group_name.ClusterInstanceGroupName"
    )
    """<p>The name of the instance group to which you want to add nodes.</p>"""
    increment_target_count_by: (
        "capo_sagemaker.types.batch_add_increment_count.BatchAddIncrementCount"
    )
    """<p>The number of nodes to add to the specified instance group. The total number of nodes across all instance groups in a single request cannot exceed 50.</p>"""
    availability_zones: NotRequired[
        "capo_sagemaker.types.cluster_availability_zones.ClusterAvailabilityZones"
    ]
    """<p>The availability zones in which to add nodes. Use this to target node placement in specific availability zones within a flexible instance group.</p>"""
    instance_types: NotRequired[
        "capo_sagemaker.types.cluster_instance_types.ClusterInstanceTypes"
    ]
    """<p>The instance types to use when adding nodes. Use this to target specific instance types within a flexible instance group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddClusterNodeSpecification) -> dict:
    out: dict = {}
    out["InstanceGroupName"] = value["instance_group_name"]
    out["IncrementTargetCountBy"] = value["increment_target_count_by"]
    if "availability_zones" in value:
        import capo_sagemaker.types.cluster_availability_zones

        out["AvailabilityZones"] = (
            capo_sagemaker.types.cluster_availability_zones._serialize_aws_json_1_1(
                value["availability_zones"]
            )
        )
    if "instance_types" in value:
        import capo_sagemaker.types.cluster_instance_types

        out["InstanceTypes"] = (
            capo_sagemaker.types.cluster_instance_types._serialize_aws_json_1_1(
                value["instance_types"]
            )
        )
    return out
