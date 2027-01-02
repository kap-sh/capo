"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplatePlacementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.dedicated_host_id
    import capo_ec2.types.integer
    import capo_ec2.types.placement_group_id
    import capo_ec2.types.placement_group_name
    import capo_ec2.types.string
    import capo_ec2.types.tenancy


class LaunchTemplatePlacementRequest(TypedDict, closed=True):
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone for the instance.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone for the instance.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> can be specified, but not both</p>"""
    affinity: NotRequired["capo_ec2.types.string.String"]
    """<p>The affinity setting for an instance on a Dedicated Host.</p>"""
    group_name: NotRequired["capo_ec2.types.placement_group_name.PlacementGroupName"]
    """<p>The name of the placement group for the instance.</p>"""
    host_id: NotRequired["capo_ec2.types.dedicated_host_id.DedicatedHostId"]
    """<p>The ID of the Dedicated Host for the instance.</p>"""
    tenancy: NotRequired["capo_ec2.types.tenancy.Tenancy"]
    """<p>The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware.</p>"""
    spread_domain: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved for future use.</p>"""
    host_resource_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the host resource group in which to launch the instances. If you specify a host resource group ARN, omit the <b>Tenancy</b> parameter or set it to <code>host</code>.</p>"""
    partition_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of the partition the instance should launch in. Valid only if the placement group strategy is set to <code>partition</code>.</p>"""
    group_id: NotRequired["capo_ec2.types.placement_group_id.PlacementGroupId"]
    """<p>The Group Id of a placement group. You must specify the Placement Group <b>Group Id</b> to launch an instance in a shared placement group.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplatePlacementRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )
    if "affinity" in value:
        pairs.append((f"{key_prefix}Affinity", str(value["affinity"])))
    if "group_name" in value:
        pairs.append((f"{key_prefix}GroupName", str(value["group_name"])))
    if "host_id" in value:
        pairs.append((f"{key_prefix}HostId", str(value["host_id"])))
    if "tenancy" in value:
        import capo_ec2.types.tenancy

        capo_ec2.types.tenancy._serialize_ec2_query(
            value["tenancy"], pairs, f"{key_prefix}Tenancy"
        )
    if "spread_domain" in value:
        pairs.append((f"{key_prefix}SpreadDomain", str(value["spread_domain"])))
    if "host_resource_group_arn" in value:
        pairs.append(
            (f"{key_prefix}HostResourceGroupArn", str(value["host_resource_group_arn"]))
        )
    if "partition_number" in value:
        pairs.append((f"{key_prefix}PartitionNumber", str(value["partition_number"])))
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
