"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateManagedInstancesProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.auto_repair_configuration
    import capo_ecs.types.infrastructure_optimization
    import capo_ecs.types.instance_launch_template_update
    import capo_ecs.types.propagate_mi_tags
    import capo_ecs.types.string


class UpdateManagedInstancesProviderConfiguration(TypedDict, closed=True):
    infrastructure_role_arn: "capo_ecs.types.string.String"
    """<p>The updated Amazon Resource Name (ARN) of the infrastructure role. The new role must have the necessary permissions to manage instances and access required Amazon Web Services services.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html">Amazon ECS infrastructure IAM role</a> in the <i>Amazon ECS Developer Guide</i>.</p>"""
    instance_launch_template: (
        "capo_ecs.types.instance_launch_template_update.InstanceLaunchTemplateUpdate"
    )
    """<p>The updated launch template configuration. Changes to the launch template affect new instances launched after the update, while existing instances continue to use their original configuration.</p>"""
    propagate_tags: NotRequired["capo_ecs.types.propagate_mi_tags.PropagateMITags"]
    """<p>The updated tag propagation setting. When changed, this affects only new instances launched after the update.</p>"""
    infrastructure_optimization: NotRequired[
        "capo_ecs.types.infrastructure_optimization.InfrastructureOptimization"
    ]
    """<p>The updated infrastructure optimization configuration. Changes to this setting affect how Amazon ECS optimizes instances going forward.</p>"""
    auto_repair_configuration: NotRequired[
        "capo_ecs.types.auto_repair_configuration.AutoRepairConfiguration"
    ]
    """<p>The updated auto repair configuration for the Amazon ECS Managed Instances capacity provider.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateManagedInstancesProviderConfiguration) -> dict:
    out: dict = {}
    out["infrastructureRoleArn"] = value["infrastructure_role_arn"]
    import capo_ecs.types.instance_launch_template_update

    out["instanceLaunchTemplate"] = (
        capo_ecs.types.instance_launch_template_update._serialize_aws_json_1_1(
            value["instance_launch_template"]
        )
    )
    if "propagate_tags" in value:
        import capo_ecs.types.propagate_mi_tags

        out["propagateTags"] = capo_ecs.types.propagate_mi_tags._serialize_aws_json_1_1(
            value["propagate_tags"]
        )
    if "infrastructure_optimization" in value:
        import capo_ecs.types.infrastructure_optimization

        out["infrastructureOptimization"] = (
            capo_ecs.types.infrastructure_optimization._serialize_aws_json_1_1(
                value["infrastructure_optimization"]
            )
        )
    if "auto_repair_configuration" in value:
        import capo_ecs.types.auto_repair_configuration

        out["autoRepairConfiguration"] = (
            capo_ecs.types.auto_repair_configuration._serialize_aws_json_1_1(
                value["auto_repair_configuration"]
            )
        )
    return out
