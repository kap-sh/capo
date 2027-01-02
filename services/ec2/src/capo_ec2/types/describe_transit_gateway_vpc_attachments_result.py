"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTransitGatewayVpcAttachmentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_vpc_attachment_list


class DescribeTransitGatewayVpcAttachmentsResult(TypedDict, closed=True):
    transit_gateway_vpc_attachments: NotRequired[
        "capo_ec2.types.transit_gateway_vpc_attachment_list.TransitGatewayVpcAttachmentList"
    ]
    """<p>Information about the VPC attachments.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTransitGatewayVpcAttachmentsResult:
    out: DescribeTransitGatewayVpcAttachmentsResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_vpc_attachments = el.find("transitGatewayVpcAttachments")
    if child_transit_gateway_vpc_attachments is not None:
        import capo_ec2.types.transit_gateway_vpc_attachment_list

        out["transit_gateway_vpc_attachments"] = (
            capo_ec2.types.transit_gateway_vpc_attachment_list._deserialize_ec2_query(
                child_transit_gateway_vpc_attachments
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
