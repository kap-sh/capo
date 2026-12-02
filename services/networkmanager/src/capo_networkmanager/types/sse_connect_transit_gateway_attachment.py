"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectTransitGatewayAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.aws_account_id
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_arn
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_id
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason
    import capo_networkmanager.types.tag_list
    import capo_networkmanager.types.transit_gateway_arn
    import capo_networkmanager.types.transit_gateway_attachment_id


class SseConnectTransitGatewayAttachment(TypedDict, closed=True):
    sse_connect_transit_gateway_attachment_id: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId"
    ]
    """<p>The ID of the SSE connect transit gateway attachment.</p>"""
    sse_connect_transit_gateway_attachment_arn: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_arn.SseConnectTransitGatewayAttachmentArn"
    ]
    """<p>The ARN of the SSE connect transit gateway attachment.</p>"""
    sse_connect_id: NotRequired["capo_networkmanager.types.sse_connect_id.SseConnectId"]
    """<p>The ID of the SSE connect.</p>"""
    owner_account_id: NotRequired[
        "capo_networkmanager.types.aws_account_id.AWSAccountId"
    ]
    """<p>The ID of the account that owns the attachment.</p>"""
    transit_gateway_arn: NotRequired[
        "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
    ]
    """<p>The ARN of the transit gateway.</p>"""
    transit_gateway_attachment_id: NotRequired[
        "capo_networkmanager.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The ID of the underlying transit gateway attachment. Use this ID to accept or reject the attachment and to configure transit gateway route table association and propagation.</p>"""
    state: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_state.SseConnectTransitGatewayAttachmentState"
    ]
    """<p>The state of the attachment. Valid values:</p> <ul> <li> <p> <code>CREATING</code> – The attachment is being created.</p> </li> <li> <p> <code>PENDING_ATTACHMENT_ACCEPTANCE</code> – The transit gateway owner must accept the attachment.</p> </li> <li> <p> <code>AVAILABLE</code> – The attachment is available for routing.</p> </li> <li> <p> <code>UPDATING</code> – An update is in progress.</p> </li> <li> <p> <code>FAILED</code> – The attachment couldn't be created or updated.</p> </li> <li> <p> <code>REJECTED</code> – The transit gateway owner rejected the attachment.</p> </li> <li> <p> <code>DELETING</code> – The attachment is being deleted.</p> </li> <li> <p> <code>DELETED</code> – The attachment was deleted.</p> </li> </ul>"""
    state_reason: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason.SseConnectTransitGatewayAttachmentStateReason"
    ]
    """<p>The reason for the current state of the attachment, if available.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the attachment was created.</p>"""
    updated_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the attachment was last updated.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags associated with the attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectTransitGatewayAttachment) -> dict:
    out: dict = {}
    if "sse_connect_transit_gateway_attachment_id" in value:
        out["SseConnectTransitGatewayAttachmentId"] = value[
            "sse_connect_transit_gateway_attachment_id"
        ]
    if "sse_connect_transit_gateway_attachment_arn" in value:
        out["SseConnectTransitGatewayAttachmentArn"] = value[
            "sse_connect_transit_gateway_attachment_arn"
        ]
    if "sse_connect_id" in value:
        out["SseConnectId"] = value["sse_connect_id"]
    if "owner_account_id" in value:
        out["OwnerAccountId"] = value["owner_account_id"]
    if "transit_gateway_arn" in value:
        out["TransitGatewayArn"] = value["transit_gateway_arn"]
    if "transit_gateway_attachment_id" in value:
        out["TransitGatewayAttachmentId"] = value["transit_gateway_attachment_id"]
    if "state" in value:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state

        out["State"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state.serialize_json(
                value["state"]
            )
        )
    if "state_reason" in value:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason

        out["StateReason"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason.serialize_json(
                value["state_reason"]
            )
        )
    if "created_at" in value:
        import capo_networkmanager.types.date_time

        out["CreatedAt"] = capo_networkmanager.types.date_time.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_networkmanager.types.date_time

        out["UpdatedAt"] = capo_networkmanager.types.date_time.serialize_json(
            value["updated_at"]
        )
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> SseConnectTransitGatewayAttachment:
    out: SseConnectTransitGatewayAttachment = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachmentId") is not None:
        out["sse_connect_transit_gateway_attachment_id"] = data[
            "SseConnectTransitGatewayAttachmentId"
        ]
    if data.get("SseConnectTransitGatewayAttachmentArn") is not None:
        out["sse_connect_transit_gateway_attachment_arn"] = data[
            "SseConnectTransitGatewayAttachmentArn"
        ]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("TransitGatewayArn") is not None:
        out["transit_gateway_arn"] = data["TransitGatewayArn"]
    if data.get("TransitGatewayAttachmentId") is not None:
        out["transit_gateway_attachment_id"] = data["TransitGatewayAttachmentId"]
    if data.get("State") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state

        out["state"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state.deserialize_json(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason

        out["state_reason"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason.deserialize_json(
                data["StateReason"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["updated_at"] = capo_networkmanager.types.date_time.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list.deserialize_json(data["Tags"])
    return out
