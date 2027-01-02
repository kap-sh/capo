"""Generated from Smithy shape ``com.amazonaws.ec2#EnableFastLaunchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.fast_launch_launch_template_specification_request
    import capo_ec2.types.fast_launch_snapshot_configuration_request
    import capo_ec2.types.image_id
    import capo_ec2.types.integer
    import capo_ec2.types.string


class EnableFastLaunchRequest(TypedDict, closed=True):
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>Specify the ID of the image for which to enable Windows fast launch.</p>"""
    resource_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of resource to use for pre-provisioning the AMI for Windows fast launch. Supported values include: <code>snapshot</code>, which is the default value.</p>"""
    snapshot_configuration: NotRequired[
        "capo_ec2.types.fast_launch_snapshot_configuration_request.FastLaunchSnapshotConfigurationRequest"
    ]
    """<p>Configuration settings for creating and managing the snapshots that are used for pre-provisioning the AMI for Windows fast launch. The associated <code>ResourceType</code> must be <code>snapshot</code>.</p>"""
    launch_template: NotRequired[
        "capo_ec2.types.fast_launch_launch_template_specification_request.FastLaunchLaunchTemplateSpecificationRequest"
    ]
    """<p>The launch template to use when launching Windows instances from pre-provisioned snapshots. Launch template parameters can include either the name or ID of the launch template, but not both.</p>"""
    max_parallel_launches: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. Value must be <code>6</code> or greater.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: EnableFastLaunchRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "image_id" in value:
        pairs.append((f"{key_prefix}ImageId", str(value["image_id"])))
    if "resource_type" in value:
        pairs.append((f"{key_prefix}ResourceType", str(value["resource_type"])))
    if "snapshot_configuration" in value:
        import capo_ec2.types.fast_launch_snapshot_configuration_request

        capo_ec2.types.fast_launch_snapshot_configuration_request._serialize_ec2_query(
            value["snapshot_configuration"], pairs, f"{key_prefix}SnapshotConfiguration"
        )
    if "launch_template" in value:
        import capo_ec2.types.fast_launch_launch_template_specification_request

        capo_ec2.types.fast_launch_launch_template_specification_request._serialize_ec2_query(
            value["launch_template"], pairs, f"{key_prefix}LaunchTemplate"
        )
    if "max_parallel_launches" in value:
        pairs.append(
            (f"{key_prefix}MaxParallelLaunches", str(value["max_parallel_launches"]))
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
