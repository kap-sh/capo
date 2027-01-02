"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateVPCConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.dns_resolver_list
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.role_arn
    import capo_quicksight.types.security_group_id_list
    import capo_quicksight.types.subnet_id_list
    import capo_quicksight.types.tag_list
    import capo_quicksight.types.vpc_connection_resource_id_restricted


class CreateVPCConnectionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID of the account where you want to create a new VPC connection.</p>"""
    vpc_connection_id: "capo_quicksight.types.vpc_connection_resource_id_restricted.VPCConnectionResourceIdRestricted"
    """<p>The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The display name for the VPC connection.</p>"""
    subnet_ids: "capo_quicksight.types.subnet_id_list.SubnetIdList"
    """<p>A list of subnet IDs for the VPC connection.</p>"""
    security_group_ids: (
        "capo_quicksight.types.security_group_id_list.SecurityGroupIdList"
    )
    """<p>A list of security group IDs for the VPC connection.</p>"""
    dns_resolvers: NotRequired[
        "capo_quicksight.types.dns_resolver_list.DnsResolverList"
    ]
    """<p>A list of IP addresses of DNS resolver endpoints for the VPC connection.</p>"""
    role_arn: "capo_quicksight.types.role_arn.RoleArn"
    """<p>The IAM role to associate with the VPC connection.</p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>A map of the key-value pairs for the resource tag or tags assigned to the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVPCConnectionRequest) -> dict:
    out: dict = {}
    out["VPCConnectionId"] = value["vpc_connection_id"]
    out["Name"] = value["name"]
    import capo_quicksight.types.subnet_id_list

    out["SubnetIds"] = capo_quicksight.types.subnet_id_list._serialize_json(
        value["subnet_ids"]
    )
    import capo_quicksight.types.security_group_id_list

    out["SecurityGroupIds"] = (
        capo_quicksight.types.security_group_id_list._serialize_json(
            value["security_group_ids"]
        )
    )
    if "dns_resolvers" in value:
        import capo_quicksight.types.dns_resolver_list

        out["DnsResolvers"] = capo_quicksight.types.dns_resolver_list._serialize_json(
            value["dns_resolvers"]
        )
    out["RoleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list._serialize_json(value["tags"])
    return out
