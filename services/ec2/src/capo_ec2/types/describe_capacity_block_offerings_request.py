"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCapacityBlockOfferingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_block_instance_type_preference_set
    import capo_ec2.types.describe_capacity_block_offerings_max_results
    import capo_ec2.types.integer
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.string


class DescribeCapacityBlockOfferingsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of instance for which the Capacity Block offering reserves capacity.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances for which to reserve capacity. Each Capacity Block can have up to 64 instances, and you can have up to 256 instances across Capacity Blocks.</p>"""
    start_date_range: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The earliest start date for the Capacity Block offering.</p>"""
    end_date_range: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The latest end date for the Capacity Block offering.</p>"""
    capacity_duration_hours: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The reservation duration for the Capacity Block, in hours. You must specify the duration in 1-day increments up 14 days, and in 7-day increments up to 182 days.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_capacity_block_offerings_max_results.DescribeCapacityBlockOfferingsMaxResults"
    ]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination">Pagination</a>.</p>"""
    ultraserver_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The EC2 UltraServer type of the Capacity Block offerings.</p>"""
    ultraserver_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of EC2 UltraServers in the offerings.</p>"""
    all_availability_zones: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Include all Availability Zones and Local Zones, regardless of your opt-in status. If you do not use this parameter, the results include available offerings from all Availability Zones in the Amazon Web Services Region and Local Zones you are opted into. </p>"""
    instance_type_preferences: NotRequired[
        "capo_ec2.types.capacity_block_instance_type_preference_set.CapacityBlockInstanceTypePreferenceSet"
    ]
    """<p>List of instance type preferences for the Capacity Block offering search. Accepts one or more instance type names. Either this or the legacy <code>InstanceType</code> parameter is required.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeCapacityBlockOfferingsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_type" in value:
        pairs.append((f"{key_prefix}InstanceType", str(value["instance_type"])))
    if "instance_count" in value:
        pairs.append((f"{key_prefix}InstanceCount", str(value["instance_count"])))
    if "start_date_range" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["start_date_range"], pairs, f"{key_prefix}StartDateRange"
        )
    if "end_date_range" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["end_date_range"], pairs, f"{key_prefix}EndDateRange"
        )
    if "capacity_duration_hours" in value:
        pairs.append(
            (
                f"{key_prefix}CapacityDurationHours",
                str(value["capacity_duration_hours"]),
            )
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "ultraserver_type" in value:
        pairs.append((f"{key_prefix}UltraserverType", str(value["ultraserver_type"])))
    if "ultraserver_count" in value:
        pairs.append((f"{key_prefix}UltraserverCount", str(value["ultraserver_count"])))
    if "all_availability_zones" in value:
        pairs.append(
            (
                f"{key_prefix}AllAvailabilityZones",
                "true" if value["all_availability_zones"] else "false",
            )
        )
    if "instance_type_preferences" in value:
        import capo_ec2.types.capacity_block_instance_type_preference_set

        capo_ec2.types.capacity_block_instance_type_preference_set._serialize_ec2_query(
            value["instance_type_preferences"],
            pairs,
            f"{key_prefix}InstanceTypePreference",
        )
