"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.accelerator_partition_layouts
    import capo_sagemaker.types.deployed_images
    import capo_sagemaker.types.instance_pool_summary_list
    import capo_sagemaker.types.production_variant_capacity_reservation_summary
    import capo_sagemaker.types.production_variant_managed_instance_scaling
    import capo_sagemaker.types.production_variant_routing_config
    import capo_sagemaker.types.production_variant_serverless_config
    import capo_sagemaker.types.production_variant_status_list
    import capo_sagemaker.types.task_count
    import capo_sagemaker.types.variant_name
    import capo_sagemaker.types.variant_weight


class ProductionVariantSummary(TypedDict, closed=True):
    variant_name: NotRequired["capo_sagemaker.types.variant_name.VariantName"]
    """<p>The name of the variant.</p>"""
    deployed_images: NotRequired["capo_sagemaker.types.deployed_images.DeployedImages"]
    """<p>An array of <code>DeployedImage</code> objects that specify the Amazon EC2 Container Registry paths of the inference images deployed on instances of this <code>ProductionVariant</code>.</p>"""
    current_weight: NotRequired["capo_sagemaker.types.variant_weight.VariantWeight"]
    """<p>The weight associated with the variant.</p>"""
    desired_weight: NotRequired["capo_sagemaker.types.variant_weight.VariantWeight"]
    """<p>The requested weight, as specified in the <code>UpdateEndpointWeightsAndCapacities</code> request. </p>"""
    current_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances associated with the variant.</p>"""
    desired_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances requested in the <code>UpdateEndpointWeightsAndCapacities</code> request. </p>"""
    instance_pools: NotRequired[
        "capo_sagemaker.types.instance_pool_summary_list.InstancePoolSummaryList"
    ]
    """<p>A list of instance pools for the production variant. Each pool indicates the instance type and the current number of instances of that type.</p>"""
    variant_status: NotRequired[
        "capo_sagemaker.types.production_variant_status_list.ProductionVariantStatusList"
    ]
    """<p>The endpoint variant status which describes the current deployment stage status or operational status.</p>"""
    current_serverless_config: NotRequired[
        "capo_sagemaker.types.production_variant_serverless_config.ProductionVariantServerlessConfig"
    ]
    """<p>The serverless configuration for the endpoint.</p>"""
    desired_serverless_config: NotRequired[
        "capo_sagemaker.types.production_variant_serverless_config.ProductionVariantServerlessConfig"
    ]
    """<p>The serverless configuration requested for the endpoint update.</p>"""
    managed_instance_scaling: NotRequired[
        "capo_sagemaker.types.production_variant_managed_instance_scaling.ProductionVariantManagedInstanceScaling"
    ]
    """<p>Settings that control the range in the number of instances that the endpoint provisions as it scales up or down to accommodate traffic. </p>"""
    routing_config: NotRequired[
        "capo_sagemaker.types.production_variant_routing_config.ProductionVariantRoutingConfig"
    ]
    """<p>Settings that control how the endpoint routes incoming traffic to the instances that the endpoint hosts.</p>"""
    capacity_reservation_config: NotRequired[
        "capo_sagemaker.types.production_variant_capacity_reservation_summary.ProductionVariantCapacityReservationSummary"
    ]
    """<p>Settings for the capacity reservation for the compute instances that SageMaker AI reserves for an endpoint. </p>"""
    accelerator_partition_layouts: NotRequired[
        "capo_sagemaker.types.accelerator_partition_layouts.AcceleratorPartitionLayouts"
    ]
    """<p>The accelerator partition layout that SageMaker applies to this production variant. On NVIDIA GPUs, the profiles are Multi-Instance GPU (MIG) profiles. SageMaker returns the accelerator partition layout as you provided it when you created the variant, without normalization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProductionVariantSummary:
    out: ProductionVariantSummary = {}  # type: ignore[typeddict-item]
    if data.get("VariantName") is not None:
        out["variant_name"] = data["VariantName"]
    if data.get("DeployedImages") is not None:
        import capo_sagemaker.types.deployed_images

        out["deployed_images"] = (
            capo_sagemaker.types.deployed_images._deserialize_aws_json_1_1(
                data["DeployedImages"]
            )
        )
    if data.get("CurrentWeight") is not None:
        out["current_weight"] = float(data["CurrentWeight"])
    if data.get("DesiredWeight") is not None:
        out["desired_weight"] = float(data["DesiredWeight"])
    if data.get("CurrentInstanceCount") is not None:
        out["current_instance_count"] = data["CurrentInstanceCount"]
    if data.get("DesiredInstanceCount") is not None:
        out["desired_instance_count"] = data["DesiredInstanceCount"]
    if data.get("InstancePools") is not None:
        import capo_sagemaker.types.instance_pool_summary_list

        out["instance_pools"] = (
            capo_sagemaker.types.instance_pool_summary_list._deserialize_aws_json_1_1(
                data["InstancePools"]
            )
        )
    if data.get("VariantStatus") is not None:
        import capo_sagemaker.types.production_variant_status_list

        out["variant_status"] = (
            capo_sagemaker.types.production_variant_status_list._deserialize_aws_json_1_1(
                data["VariantStatus"]
            )
        )
    if data.get("CurrentServerlessConfig") is not None:
        import capo_sagemaker.types.production_variant_serverless_config

        out["current_serverless_config"] = (
            capo_sagemaker.types.production_variant_serverless_config._deserialize_aws_json_1_1(
                data["CurrentServerlessConfig"]
            )
        )
    if data.get("DesiredServerlessConfig") is not None:
        import capo_sagemaker.types.production_variant_serverless_config

        out["desired_serverless_config"] = (
            capo_sagemaker.types.production_variant_serverless_config._deserialize_aws_json_1_1(
                data["DesiredServerlessConfig"]
            )
        )
    if data.get("ManagedInstanceScaling") is not None:
        import capo_sagemaker.types.production_variant_managed_instance_scaling

        out["managed_instance_scaling"] = (
            capo_sagemaker.types.production_variant_managed_instance_scaling._deserialize_aws_json_1_1(
                data["ManagedInstanceScaling"]
            )
        )
    if data.get("RoutingConfig") is not None:
        import capo_sagemaker.types.production_variant_routing_config

        out["routing_config"] = (
            capo_sagemaker.types.production_variant_routing_config._deserialize_aws_json_1_1(
                data["RoutingConfig"]
            )
        )
    if data.get("CapacityReservationConfig") is not None:
        import capo_sagemaker.types.production_variant_capacity_reservation_summary

        out["capacity_reservation_config"] = (
            capo_sagemaker.types.production_variant_capacity_reservation_summary._deserialize_aws_json_1_1(
                data["CapacityReservationConfig"]
            )
        )
    if data.get("AcceleratorPartitionLayouts") is not None:
        import capo_sagemaker.types.accelerator_partition_layouts

        out["accelerator_partition_layouts"] = (
            capo_sagemaker.types.accelerator_partition_layouts._deserialize_aws_json_1_1(
                data["AcceleratorPartitionLayouts"]
            )
        )
    return out
