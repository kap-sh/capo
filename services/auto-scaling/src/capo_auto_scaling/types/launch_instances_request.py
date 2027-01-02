"""Generated from Smithy shape ``com.amazonaws.autoscaling#LaunchInstancesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.availability_zone_ids_limit1
    import capo_auto_scaling.types.availability_zones_limit1
    import capo_auto_scaling.types.client_token
    import capo_auto_scaling.types.requested_capacity
    import capo_auto_scaling.types.retry_strategy
    import capo_auto_scaling.types.subnet_ids_limit1
    import capo_auto_scaling.types.xml_string_max_len255


class LaunchInstancesRequest(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p> The name of the Auto Scaling group to launch instances into. </p>"""
    requested_capacity: NotRequired[
        "capo_auto_scaling.types.requested_capacity.RequestedCapacity"
    ]
    """<p> The number of instances to launch. Although this value can exceed 100 for instance weights, the actual instance count is limited to 100 instances per launch. </p>"""
    client_token: NotRequired["capo_auto_scaling.types.client_token.ClientToken"]
    """<p> A unique, case-sensitive identifier to ensure idempotency of the request. </p>"""
    availability_zones: NotRequired[
        "capo_auto_scaling.types.availability_zones_limit1.AvailabilityZonesLimit1"
    ]
    """<p> The Availability Zones for the instance launch. Must match or be included in the Auto Scaling group's Availability Zone configuration. Either <code>AvailabilityZones</code> or <code>SubnetIds</code> must be specified for groups with multiple Availability Zone configurations. </p>"""
    availability_zone_ids: NotRequired[
        "capo_auto_scaling.types.availability_zone_ids_limit1.AvailabilityZoneIdsLimit1"
    ]
    """<p> A list of Availability Zone IDs where instances should be launched. Must match or be included in the group's AZ configuration. You cannot specify both AvailabilityZones and AvailabilityZoneIds. Required for multi-AZ groups, optional for single-AZ groups. </p>"""
    subnet_ids: NotRequired["capo_auto_scaling.types.subnet_ids_limit1.SubnetIdsLimit1"]
    """<p> The subnet IDs for the instance launch. Either <code>AvailabilityZones</code> or <code>SubnetIds</code> must be specified. If both are specified, the subnets must reside in the specified Availability Zones. </p>"""
    retry_strategy: NotRequired["capo_auto_scaling.types.retry_strategy.RetryStrategy"]
    """<p> Specifies whether to retry asynchronously if the synchronous launch fails. Valid values are NONE (default, no async retry) and RETRY_WITH_GROUP_CONFIGURATION (increase desired capacity and retry with group configuration). </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: LaunchInstancesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "requested_capacity" in value:
        pairs.append(
            (f"{key_prefix}RequestedCapacity", str(value["requested_capacity"]))
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "availability_zones" in value:
        import capo_auto_scaling.types.availability_zones_limit1

        capo_auto_scaling.types.availability_zones_limit1._serialize_query(
            value["availability_zones"], pairs, f"{key_prefix}AvailabilityZones"
        )
    if "availability_zone_ids" in value:
        import capo_auto_scaling.types.availability_zone_ids_limit1

        capo_auto_scaling.types.availability_zone_ids_limit1._serialize_query(
            value["availability_zone_ids"], pairs, f"{key_prefix}AvailabilityZoneIds"
        )
    if "subnet_ids" in value:
        import capo_auto_scaling.types.subnet_ids_limit1

        capo_auto_scaling.types.subnet_ids_limit1._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
    if "retry_strategy" in value:
        import capo_auto_scaling.types.retry_strategy

        capo_auto_scaling.types.retry_strategy._serialize_query(
            value["retry_strategy"], pairs, f"{key_prefix}RetryStrategy"
        )
