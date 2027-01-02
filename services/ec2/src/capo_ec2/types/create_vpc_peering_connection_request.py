"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVpcPeeringConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.create_peering_connection_options_request
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list
    import capo_ec2.types.vpc_id


class CreateVpcPeeringConnectionRequest(TypedDict, closed=True):
    peer_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region code for the accepter VPC, if the accepter VPC is located in a Region other than the Region in which you make the request.</p> <p>Default: The Region in which you make the request.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the peering connection.</p>"""
    requester_peering_connection_options: NotRequired[
        "capo_ec2.types.create_peering_connection_options_request.CreatePeeringConnectionOptionsRequest"
    ]
    """<p>The VPC peering connection options to apply to the requester VPC.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    vpc_id: NotRequired["capo_ec2.types.vpc_id.VpcId"]
    """<p>The ID of the requester VPC. You must specify this parameter in the request.</p>"""
    peer_vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC with which you are creating the VPC peering connection. You must specify this parameter in the request.</p>"""
    peer_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the owner of the accepter VPC.</p> <p>Default: Your Amazon Web Services account ID</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVpcPeeringConnectionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "peer_region" in value:
        pairs.append((f"{key_prefix}PeerRegion", str(value["peer_region"])))
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "requester_peering_connection_options" in value:
        import capo_ec2.types.create_peering_connection_options_request

        capo_ec2.types.create_peering_connection_options_request._serialize_ec2_query(
            value["requester_peering_connection_options"],
            pairs,
            f"{key_prefix}RequesterPeeringConnectionOptions",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "peer_vpc_id" in value:
        pairs.append((f"{key_prefix}PeerVpcId", str(value["peer_vpc_id"])))
    if "peer_owner_id" in value:
        pairs.append((f"{key_prefix}PeerOwnerId", str(value["peer_owner_id"])))
