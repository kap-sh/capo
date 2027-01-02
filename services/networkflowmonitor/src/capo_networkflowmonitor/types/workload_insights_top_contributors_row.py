"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#WorkloadInsightsTopContributorsRow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.account_id
    import capo_networkflowmonitor.types.availability_zone
    import capo_networkflowmonitor.types.aws_region
    import capo_networkflowmonitor.types.subnet_arn
    import capo_networkflowmonitor.types.subnet_id
    import capo_networkflowmonitor.types.vpc_arn
    import capo_networkflowmonitor.types.vpc_id


class WorkloadInsightsTopContributorsRow(TypedDict, closed=True):
    account_id: NotRequired["capo_networkflowmonitor.types.account_id.AccountId"]
    """<p>The account ID for a specific row of data.</p>"""
    local_subnet_id: NotRequired["capo_networkflowmonitor.types.subnet_id.SubnetId"]
    """<p>The subnet identifier for the local resource.</p>"""
    local_az: NotRequired[
        "capo_networkflowmonitor.types.availability_zone.AvailabilityZone"
    ]
    """<p>The identifier for the Availability Zone where the local resource is located.</p>"""
    local_vpc_id: NotRequired["capo_networkflowmonitor.types.vpc_id.VpcId"]
    """<p>The identifier for the VPC for the local resource.</p>"""
    local_region: NotRequired["capo_networkflowmonitor.types.aws_region.AwsRegion"]
    """<p>The Amazon Web Services Region where the local resource is located.</p>"""
    remote_identifier: NotRequired["str"]
    """<p>The identifier of a remote resource. For a VPC or subnet, this identifier is the VPC Amazon Resource Name (ARN) or subnet ARN. For an Availability Zone, this identifier is the AZ name, for example, us-west-2b. For an Amazon Web Services Region , this identifier is the Region name, for example, us-west-2.</p>"""
    value: NotRequired["int"]
    """<p>The value for a metric.</p>"""
    local_subnet_arn: NotRequired["capo_networkflowmonitor.types.subnet_arn.SubnetArn"]
    """<p>The Amazon Resource Name (ARN) of a local subnet.</p>"""
    local_vpc_arn: NotRequired["capo_networkflowmonitor.types.vpc_arn.VpcArn"]
    """<p>The Amazon Resource Name (ARN) of a local VPC.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkloadInsightsTopContributorsRow:
    out: WorkloadInsightsTopContributorsRow = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("localSubnetId") is not None:
        out["local_subnet_id"] = data["localSubnetId"]
    if data.get("localAz") is not None:
        out["local_az"] = data["localAz"]
    if data.get("localVpcId") is not None:
        out["local_vpc_id"] = data["localVpcId"]
    if data.get("localRegion") is not None:
        out["local_region"] = data["localRegion"]
    if data.get("remoteIdentifier") is not None:
        out["remote_identifier"] = data["remoteIdentifier"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("localSubnetArn") is not None:
        out["local_subnet_arn"] = data["localSubnetArn"]
    if data.get("localVpcArn") is not None:
        out["local_vpc_arn"] = data["localVpcArn"]
    return out
