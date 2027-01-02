"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticsearchDomainVPCOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.non_empty_string_list


class AwsElasticsearchDomainVPCOptions(TypedDict, closed=True):
    availability_zones: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The list of Availability Zones associated with the VPC subnets.</p>"""
    security_group_ids: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The list of security group IDs associated with the VPC endpoints for the domain.</p>"""
    subnet_ids: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>A list of subnet IDs associated with the VPC endpoints for the domain.</p>"""
    vpc_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>ID for the VPC.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticsearchDomainVPCOptions) -> dict:
    out: dict = {}
    if "availability_zones" in value:
        import capo_securityhub.types.non_empty_string_list

        out["AvailabilityZones"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["availability_zones"]
            )
        )
    if "security_group_ids" in value:
        import capo_securityhub.types.non_empty_string_list

        out["SecurityGroupIds"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["security_group_ids"]
            )
        )
    if "subnet_ids" in value:
        import capo_securityhub.types.non_empty_string_list

        out["SubnetIds"] = capo_securityhub.types.non_empty_string_list._serialize_json(
            value["subnet_ids"]
        )
    if "vpc_id" in value:
        out["VPCId"] = value["vpc_id"]
    return out


def _deserialize_json(data: dict) -> AwsElasticsearchDomainVPCOptions:
    out: AwsElasticsearchDomainVPCOptions = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityZones") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["availability_zones"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["AvailabilityZones"]
            )
        )
    if data.get("SecurityGroupIds") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["security_group_ids"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    if data.get("SubnetIds") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["subnet_ids"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["SubnetIds"]
            )
        )
    if data.get("VPCId") is not None:
        out["vpc_id"] = data["VPCId"]
    return out
