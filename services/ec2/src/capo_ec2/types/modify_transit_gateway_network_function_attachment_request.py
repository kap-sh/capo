"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTransitGatewayNetworkFunctionAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_function_attachment_az_id_list
    import capo_ec2.types.network_function_attachment_az_name_list
    import capo_ec2.types.transit_gateway_attachment_id


class ModifyTransitGatewayNetworkFunctionAttachmentRequest(TypedDict, closed=True):
    transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the network function attachment.</p>"""
    add_availability_zones: NotRequired[
        "capo_ec2.types.network_function_attachment_az_name_list.NetworkFunctionAttachmentAZNameList"
    ]
    """<p>The names of the Availability Zones to add to the attachment. You can't add and remove the same Availability Zone in a single request.</p>"""
    add_availability_zone_ids: NotRequired[
        "capo_ec2.types.network_function_attachment_az_id_list.NetworkFunctionAttachmentAZIdList"
    ]
    """<p>The IDs of the Availability Zones to add to the attachment. You can't add and remove the same Availability Zone in a single request.</p>"""
    remove_availability_zones: NotRequired[
        "capo_ec2.types.network_function_attachment_az_name_list.NetworkFunctionAttachmentAZNameList"
    ]
    """<p>The names of the Availability Zones to remove from the attachment. Each Availability Zone must be currently in the attachment.</p>"""
    remove_availability_zone_ids: NotRequired[
        "capo_ec2.types.network_function_attachment_az_id_list.NetworkFunctionAttachmentAZIdList"
    ]
    """<p>The IDs of the Availability Zones to remove from the attachment. Each Availability Zone must be currently in the attachment.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyTransitGatewayNetworkFunctionAttachmentRequest,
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
    if "add_availability_zones" in value:
        import capo_ec2.types.network_function_attachment_az_name_list

        capo_ec2.types.network_function_attachment_az_name_list._serialize_ec2_query(
            value["add_availability_zones"], pairs, f"{key_prefix}AddAvailabilityZone"
        )
    if "add_availability_zone_ids" in value:
        import capo_ec2.types.network_function_attachment_az_id_list

        capo_ec2.types.network_function_attachment_az_id_list._serialize_ec2_query(
            value["add_availability_zone_ids"],
            pairs,
            f"{key_prefix}AddAvailabilityZoneId",
        )
    if "remove_availability_zones" in value:
        import capo_ec2.types.network_function_attachment_az_name_list

        capo_ec2.types.network_function_attachment_az_name_list._serialize_ec2_query(
            value["remove_availability_zones"],
            pairs,
            f"{key_prefix}RemoveAvailabilityZone",
        )
    if "remove_availability_zone_ids" in value:
        import capo_ec2.types.network_function_attachment_az_id_list

        capo_ec2.types.network_function_attachment_az_id_list._serialize_ec2_query(
            value["remove_availability_zone_ids"],
            pairs,
            f"{key_prefix}RemoveAvailabilityZoneId",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
