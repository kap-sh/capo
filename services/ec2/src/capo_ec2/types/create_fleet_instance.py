"""Generated from Smithy shape ``com.amazonaws.ec2#CreateFleetInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.availability_zone_name
    import capo_ec2.types.instance_ids_set
    import capo_ec2.types.instance_lifecycle
    import capo_ec2.types.instance_type
    import capo_ec2.types.launch_template_and_overrides_response
    import capo_ec2.types.platform_values
    import capo_ec2.types.subnet_id


class CreateFleetInstance(TypedDict, closed=True):
    launch_template_and_overrides: NotRequired[
        "capo_ec2.types.launch_template_and_overrides_response.LaunchTemplateAndOverridesResponse"
    ]
    """<p>The launch templates and overrides that were used for launching the instances. The values that you specify in the Overrides replace the values in the launch template.</p>"""
    lifecycle: NotRequired["capo_ec2.types.instance_lifecycle.InstanceLifecycle"]
    """<p>Indicates if the instance that was launched is a Spot, On-Demand, Capacity Block for ML, or interruptible Capacity Reservation instance.</p>"""
    instance_ids: NotRequired["capo_ec2.types.instance_ids_set.InstanceIdsSet"]
    """<p>The IDs of the instances.</p>"""
    instance_type: NotRequired["capo_ec2.types.instance_type.InstanceType"]
    """<p>The instance type.</p>"""
    platform: NotRequired["capo_ec2.types.platform_values.PlatformValues"]
    """<p>The value is <code>windows</code> for Windows instances in an EC2 Fleet. Otherwise, the value is blank.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone in which the instance was launched. For example, <code>use2-az1</code>.</p> <p>Supported only for fleets of type <code>instant</code>.</p>"""
    availability_zone: NotRequired[
        "capo_ec2.types.availability_zone_name.AvailabilityZoneName"
    ]
    """<p>The name of the Availability Zone in which the instance was launched. For example, <code>us-east-2a</code>.</p> <p>Supported only for fleets of type <code>instant</code>.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet in which the instance was launched.</p> <p>Supported only for fleets of type <code>instant</code>.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateFleetInstance:
    out: CreateFleetInstance = {}  # type: ignore[typeddict-item]
    child_launch_template_and_overrides = el.find("launchTemplateAndOverrides")
    if child_launch_template_and_overrides is not None:
        import capo_ec2.types.launch_template_and_overrides_response

        out["launch_template_and_overrides"] = (
            capo_ec2.types.launch_template_and_overrides_response._deserialize_ec2_query(
                child_launch_template_and_overrides
            )
        )
    child_lifecycle = el.find("lifecycle")
    if child_lifecycle is not None:
        import capo_ec2.types.instance_lifecycle

        out["lifecycle"] = capo_ec2.types.instance_lifecycle._deserialize_ec2_query(
            child_lifecycle
        )
    child_instance_ids = el.find("instanceIds")
    if child_instance_ids is not None:
        import capo_ec2.types.instance_ids_set

        out["instance_ids"] = capo_ec2.types.instance_ids_set._deserialize_ec2_query(
            child_instance_ids
        )
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        import capo_ec2.types.instance_type

        out["instance_type"] = capo_ec2.types.instance_type._deserialize_ec2_query(
            child_instance_type
        )
    child_platform = el.find("platform")
    if child_platform is not None:
        import capo_ec2.types.platform_values

        out["platform"] = capo_ec2.types.platform_values._deserialize_ec2_query(
            child_platform
        )
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    return out
