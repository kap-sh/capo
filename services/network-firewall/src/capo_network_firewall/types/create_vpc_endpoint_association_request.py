"""Generated from Smithy shape ``com.amazonaws.networkfirewall#CreateVpcEndpointAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.description
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.subnet_mapping
    import capo_network_firewall.types.tag_list
    import capo_network_firewall.types.vpc_id


class CreateVpcEndpointAssociationRequest(TypedDict, closed=True):
    firewall_arn: "capo_network_firewall.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the firewall.</p>"""
    vpc_id: "capo_network_firewall.types.vpc_id.VpcId"
    """<p>The unique identifier of the VPC where you want to create a firewall endpoint. </p>"""
    subnet_mapping: "capo_network_firewall.types.subnet_mapping.SubnetMapping"
    description: NotRequired["capo_network_firewall.types.description.Description"]
    """<p>A description of the VPC endpoint association. </p>"""
    tags: NotRequired["capo_network_firewall.types.tag_list.TagList"]
    """<p>The key:value pairs to associate with the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateVpcEndpointAssociationRequest) -> dict:
    out: dict = {}
    out["FirewallArn"] = value["firewall_arn"]
    out["VpcId"] = value["vpc_id"]
    import capo_network_firewall.types.subnet_mapping

    out["SubnetMapping"] = (
        capo_network_firewall.types.subnet_mapping._serialize_aws_json_1_0(
            value["subnet_mapping"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateVpcEndpointAssociationRequest) -> dict:
    out: dict = {}
    out["FirewallArn"] = value["firewall_arn"]
    out["VpcId"] = value["vpc_id"]
    import capo_network_firewall.types.subnet_mapping

    out["SubnetMapping"] = capo_network_firewall.types.subnet_mapping._serialize_cbor(
        value["subnet_mapping"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list._serialize_cbor(
            value["tags"]
        )
    return out
