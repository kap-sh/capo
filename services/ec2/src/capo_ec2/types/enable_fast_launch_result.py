"""Generated from Smithy shape ``com.amazonaws.ec2#EnableFastLaunchResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.fast_launch_launch_template_specification_response
    import capo_ec2.types.fast_launch_resource_type
    import capo_ec2.types.fast_launch_snapshot_configuration_response
    import capo_ec2.types.fast_launch_state_code
    import capo_ec2.types.image_id
    import capo_ec2.types.integer
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.string


class EnableFastLaunchResult(TypedDict, closed=True):
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The image ID that identifies the AMI for which Windows fast launch was enabled.</p>"""
    resource_type: NotRequired[
        "capo_ec2.types.fast_launch_resource_type.FastLaunchResourceType"
    ]
    """<p>The type of resource that was defined for pre-provisioning the AMI for Windows fast launch.</p>"""
    snapshot_configuration: NotRequired[
        "capo_ec2.types.fast_launch_snapshot_configuration_response.FastLaunchSnapshotConfigurationResponse"
    ]
    """<p>Settings to create and manage the pre-provisioned snapshots that Amazon EC2 uses for faster launches from the Windows AMI. This property is returned when the associated <code>resourceType</code> is <code>snapshot</code>.</p>"""
    launch_template: NotRequired[
        "capo_ec2.types.fast_launch_launch_template_specification_response.FastLaunchLaunchTemplateSpecificationResponse"
    ]
    """<p>The launch template that is used when launching Windows instances from pre-provisioned snapshots.</p>"""
    max_parallel_launches: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The owner ID for the AMI for which Windows fast launch was enabled.</p>"""
    state: NotRequired["capo_ec2.types.fast_launch_state_code.FastLaunchStateCode"]
    """<p>The current state of Windows fast launch for the specified AMI.</p>"""
    state_transition_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason that the state changed for Windows fast launch for the AMI.</p>"""
    state_transition_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The time that the state changed for Windows fast launch for the AMI.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EnableFastLaunchResult:
    out: EnableFastLaunchResult = {}  # type: ignore[typeddict-item]
    child_image_id = el.find("imageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.fast_launch_resource_type

        out["resource_type"] = (
            capo_ec2.types.fast_launch_resource_type._deserialize_ec2_query(
                child_resource_type
            )
        )
    child_snapshot_configuration = el.find("snapshotConfiguration")
    if child_snapshot_configuration is not None:
        import capo_ec2.types.fast_launch_snapshot_configuration_response

        out["snapshot_configuration"] = (
            capo_ec2.types.fast_launch_snapshot_configuration_response._deserialize_ec2_query(
                child_snapshot_configuration
            )
        )
    child_launch_template = el.find("launchTemplate")
    if child_launch_template is not None:
        import capo_ec2.types.fast_launch_launch_template_specification_response

        out["launch_template"] = (
            capo_ec2.types.fast_launch_launch_template_specification_response._deserialize_ec2_query(
                child_launch_template
            )
        )
    child_max_parallel_launches = el.find("maxParallelLaunches")
    if child_max_parallel_launches is not None:
        out["max_parallel_launches"] = int(child_max_parallel_launches.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.fast_launch_state_code

        out["state"] = capo_ec2.types.fast_launch_state_code._deserialize_ec2_query(
            child_state
        )
    child_state_transition_reason = el.find("stateTransitionReason")
    if child_state_transition_reason is not None:
        out["state_transition_reason"] = str(child_state_transition_reason.text or "")
    child_state_transition_time = el.find("stateTransitionTime")
    if child_state_transition_time is not None:
        import capo_ec2.types.millisecond_date_time

        out["state_transition_time"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_state_transition_time
            )
        )
    return out
