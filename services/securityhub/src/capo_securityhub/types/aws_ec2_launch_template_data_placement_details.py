"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataPlacementDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsEc2LaunchTemplateDataPlacementDetails(TypedDict, closed=True):
    affinity: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The affinity setting for an instance on an EC2 Dedicated Host. </p>"""
    availability_zone: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Availability Zone for the instance. </p>"""
    group_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the placement group for the instance. </p>"""
    host_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The ID of the Dedicated Host for the instance. </p>"""
    host_resource_group_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Amazon Resource Name (ARN) of the host resource group in which to launch the instances. </p>"""
    partition_number: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The number of the partition the instance should launch in. </p>"""
    spread_domain: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Reserved for future use. </p>"""
    tenancy: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The tenancy of the instance (if the instance is running in a VPC). An instance with a tenancy of dedicated runs on single-tenant hardware. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2LaunchTemplateDataPlacementDetails) -> dict:
    out: dict = {}
    if "affinity" in value:
        out["Affinity"] = value["affinity"]
    if "availability_zone" in value:
        out["AvailabilityZone"] = value["availability_zone"]
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    if "host_id" in value:
        out["HostId"] = value["host_id"]
    if "host_resource_group_arn" in value:
        out["HostResourceGroupArn"] = value["host_resource_group_arn"]
    if "partition_number" in value:
        out["PartitionNumber"] = value["partition_number"]
    if "spread_domain" in value:
        out["SpreadDomain"] = value["spread_domain"]
    if "tenancy" in value:
        out["Tenancy"] = value["tenancy"]
    return out


def _deserialize_json(data: dict) -> AwsEc2LaunchTemplateDataPlacementDetails:
    out: AwsEc2LaunchTemplateDataPlacementDetails = {}  # type: ignore[typeddict-item]
    if data.get("Affinity") is not None:
        out["affinity"] = data["Affinity"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("HostId") is not None:
        out["host_id"] = data["HostId"]
    if data.get("HostResourceGroupArn") is not None:
        out["host_resource_group_arn"] = data["HostResourceGroupArn"]
    if data.get("PartitionNumber") is not None:
        out["partition_number"] = data["PartitionNumber"]
    if data.get("SpreadDomain") is not None:
        out["spread_domain"] = data["SpreadDomain"]
    if data.get("Tenancy") is not None:
        out["tenancy"] = data["Tenancy"]
    return out
