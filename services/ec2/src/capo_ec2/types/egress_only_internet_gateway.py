"""Generated from Smithy shape ``com.amazonaws.ec2#EgressOnlyInternetGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.egress_only_internet_gateway_id
    import capo_ec2.types.internet_gateway_attachment_list
    import capo_ec2.types.tag_list


class EgressOnlyInternetGateway(TypedDict, closed=True):
    attachments: NotRequired[
        "capo_ec2.types.internet_gateway_attachment_list.InternetGatewayAttachmentList"
    ]
    """<p>Information about the attachment of the egress-only internet gateway.</p>"""
    egress_only_internet_gateway_id: NotRequired[
        "capo_ec2.types.egress_only_internet_gateway_id.EgressOnlyInternetGatewayId"
    ]
    """<p>The ID of the egress-only internet gateway.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the egress-only internet gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EgressOnlyInternetGateway:
    out: EgressOnlyInternetGateway = {}  # type: ignore[typeddict-item]
    child_attachments = el.find("attachmentSet")
    if child_attachments is not None:
        import capo_ec2.types.internet_gateway_attachment_list

        out["attachments"] = (
            capo_ec2.types.internet_gateway_attachment_list._deserialize_ec2_query(
                child_attachments
            )
        )
    child_egress_only_internet_gateway_id = el.find("egressOnlyInternetGatewayId")
    if child_egress_only_internet_gateway_id is not None:
        out["egress_only_internet_gateway_id"] = str(
            child_egress_only_internet_gateway_id.text or ""
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
