"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMeteringPolicyRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_attachment_id
    import capo_ec2.types.transit_gateway_attachment_resource_type


class TransitGatewayMeteringPolicyRule(TypedDict, closed=True):
    source_transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the source transit gateway attachment.</p>"""
    source_transit_gateway_attachment_type: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_resource_type.TransitGatewayAttachmentResourceType"
    ]
    """<p>The type of the source transit gateway attachment. Note that the <code>tgw-peering</code> resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type.</p>"""
    source_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The source CIDR block for the rule.</p>"""
    source_port_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The source port range for the rule.</p>"""
    destination_transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the destination transit gateway attachment.</p>"""
    destination_transit_gateway_attachment_type: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_resource_type.TransitGatewayAttachmentResourceType"
    ]
    """<p>The type of the destination transit gateway attachment. Note that the <code>tgw-peering</code> resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type.</p>"""
    destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination CIDR block for the rule.</p>"""
    destination_port_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination port range for the rule.</p>"""
    protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>The protocol for the rule (1, 6, 17, etc.).</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMeteringPolicyRule:
    out: TransitGatewayMeteringPolicyRule = {}  # type: ignore[typeddict-item]
    child_source_transit_gateway_attachment_id = el.find(
        "sourceTransitGatewayAttachmentId"
    )
    if child_source_transit_gateway_attachment_id is not None:
        out["source_transit_gateway_attachment_id"] = str(
            child_source_transit_gateway_attachment_id.text or ""
        )
    child_source_transit_gateway_attachment_type = el.find(
        "sourceTransitGatewayAttachmentType"
    )
    if child_source_transit_gateway_attachment_type is not None:
        import capo_ec2.types.transit_gateway_attachment_resource_type

        out["source_transit_gateway_attachment_type"] = (
            capo_ec2.types.transit_gateway_attachment_resource_type._deserialize_ec2_query(
                child_source_transit_gateway_attachment_type
            )
        )
    child_source_cidr_block = el.find("sourceCidrBlock")
    if child_source_cidr_block is not None:
        out["source_cidr_block"] = str(child_source_cidr_block.text or "")
    child_source_port_range = el.find("sourcePortRange")
    if child_source_port_range is not None:
        out["source_port_range"] = str(child_source_port_range.text or "")
    child_destination_transit_gateway_attachment_id = el.find(
        "destinationTransitGatewayAttachmentId"
    )
    if child_destination_transit_gateway_attachment_id is not None:
        out["destination_transit_gateway_attachment_id"] = str(
            child_destination_transit_gateway_attachment_id.text or ""
        )
    child_destination_transit_gateway_attachment_type = el.find(
        "destinationTransitGatewayAttachmentType"
    )
    if child_destination_transit_gateway_attachment_type is not None:
        import capo_ec2.types.transit_gateway_attachment_resource_type

        out["destination_transit_gateway_attachment_type"] = (
            capo_ec2.types.transit_gateway_attachment_resource_type._deserialize_ec2_query(
                child_destination_transit_gateway_attachment_type
            )
        )
    child_destination_cidr_block = el.find("destinationCidrBlock")
    if child_destination_cidr_block is not None:
        out["destination_cidr_block"] = str(child_destination_cidr_block.text or "")
    child_destination_port_range = el.find("destinationPortRange")
    if child_destination_port_range is not None:
        out["destination_port_range"] = str(child_destination_port_range.text or "")
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        out["protocol"] = str(child_protocol.text or "")
    return out
