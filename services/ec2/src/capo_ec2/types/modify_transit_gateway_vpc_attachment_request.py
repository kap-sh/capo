"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTransitGatewayVpcAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.modify_transit_gateway_vpc_attachment_request_options
    import capo_ec2.types.transit_gateway_attachment_id
    import capo_ec2.types.transit_gateway_subnet_id_list


class ModifyTransitGatewayVpcAttachmentRequest(TypedDict, closed=True):
    transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the attachment.</p>"""
    add_subnet_ids: NotRequired[
        "capo_ec2.types.transit_gateway_subnet_id_list.TransitGatewaySubnetIdList"
    ]
    """<p>The IDs of one or more subnets to add. You can specify at most one subnet per Availability Zone.</p>"""
    remove_subnet_ids: NotRequired[
        "capo_ec2.types.transit_gateway_subnet_id_list.TransitGatewaySubnetIdList"
    ]
    """<p>The IDs of one or more subnets to remove.</p>"""
    options: NotRequired[
        "capo_ec2.types.modify_transit_gateway_vpc_attachment_request_options.ModifyTransitGatewayVpcAttachmentRequestOptions"
    ]
    """<p>The new VPC attachment options.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyTransitGatewayVpcAttachmentRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "transit_gateway_attachment_id" in value:
        pairs.append(
            (
                f"{key_prefix}TransitGatewayAttachmentId",
                str(value["transit_gateway_attachment_id"]),
            )
        )
    if "add_subnet_ids" in value:
        import capo_ec2.types.transit_gateway_subnet_id_list

        capo_ec2.types.transit_gateway_subnet_id_list._serialize_ec2_query(
            value["add_subnet_ids"], pairs, f"{key_prefix}AddSubnetIds"
        )
    if "remove_subnet_ids" in value:
        import capo_ec2.types.transit_gateway_subnet_id_list

        capo_ec2.types.transit_gateway_subnet_id_list._serialize_ec2_query(
            value["remove_subnet_ids"], pairs, f"{key_prefix}RemoveSubnetIds"
        )
    if "options" in value:
        import capo_ec2.types.modify_transit_gateway_vpc_attachment_request_options

        capo_ec2.types.modify_transit_gateway_vpc_attachment_request_options._serialize_ec2_query(
            value["options"], pairs, f"{key_prefix}Options"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
