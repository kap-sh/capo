"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnect``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.sse_connect_arn
    import capo_networkmanager.types.sse_connect_attachment_region_list
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.sse_connect_partner_link_status
    import capo_networkmanager.types.sse_connect_state
    import capo_networkmanager.types.sse_region_list
    import capo_networkmanager.types.sse_vendor
    import capo_networkmanager.types.tag_list


class SseConnect(TypedDict, closed=True):
    sse_connect_id: NotRequired["capo_networkmanager.types.sse_connect_id.SseConnectId"]
    """<p>The ID of the SSE connect.</p>"""
    sse_connect_arn: NotRequired[
        "capo_networkmanager.types.sse_connect_arn.SseConnectArn"
    ]
    """<p>The ARN of the SSE connect.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of the SSE connect.</p>"""
    sse_regions: NotRequired["capo_networkmanager.types.sse_region_list.SseRegionList"]
    """<p>The Regions where the SSE connect peers with the SSE provider, and the peer health in each Region.</p>"""
    attachment_regions: NotRequired[
        "capo_networkmanager.types.sse_connect_attachment_region_list.SseConnectAttachmentRegionList"
    ]
    """<p>The Regions where the SSE connect has attachments.</p>"""
    sse_vendor: NotRequired["capo_networkmanager.types.sse_vendor.SseVendor"]
    """<p>The SSE provider.</p>"""
    state: NotRequired["capo_networkmanager.types.sse_connect_state.SseConnectState"]
    """<p>The state of the SSE connect. Valid values:</p> <ul> <li> <p> <code>CREATING</code> – The SSE connect is being created.</p> </li> <li> <p> <code>AVAILABLE</code> – The SSE connect is available for use.</p> </li> <li> <p> <code>UPDATING</code> – An update is in progress.</p> </li> <li> <p> <code>FAILED</code> – The operation didn't complete.</p> </li> <li> <p> <code>DELETING</code> – The SSE connect is being deleted.</p> </li> <li> <p> <code>DELETED</code> – The SSE connect was deleted.</p> </li> </ul>"""
    partner_link_status: NotRequired[
        "capo_networkmanager.types.sse_connect_partner_link_status.SseConnectPartnerLinkStatus"
    ]
    """<p>The status of the link between the SSE connect and your account with the SSE provider. The link status is separate from the state of the SSE connect. Link the SSE connect before you add attachments.</p> <ul> <li> <p> <code>PENDING</code> – Account linking is in progress.</p> </li> <li> <p> <code>LINKED</code> – Account linking is complete.</p> </li> <li> <p> <code>NOT_LINKED</code> – The SSE connect isn't linked to an account with the SSE provider.</p> </li> </ul>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the SSE connect was created.</p>"""
    updated_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the SSE connect was last updated.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags associated with the SSE connect.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnect) -> dict:
    out: dict = {}
    if "sse_connect_id" in value:
        out["SseConnectId"] = value["sse_connect_id"]
    if "sse_connect_arn" in value:
        out["SseConnectArn"] = value["sse_connect_arn"]
    if "description" in value:
        out["Description"] = value["description"]
    if "sse_regions" in value:
        import capo_networkmanager.types.sse_region_list

        out["SseRegions"] = capo_networkmanager.types.sse_region_list.serialize_json(
            value["sse_regions"]
        )
    if "attachment_regions" in value:
        import capo_networkmanager.types.sse_connect_attachment_region_list

        out["AttachmentRegions"] = (
            capo_networkmanager.types.sse_connect_attachment_region_list.serialize_json(
                value["attachment_regions"]
            )
        )
    if "sse_vendor" in value:
        out["SseVendor"] = value["sse_vendor"]
    if "state" in value:
        import capo_networkmanager.types.sse_connect_state

        out["State"] = capo_networkmanager.types.sse_connect_state.serialize_json(
            value["state"]
        )
    if "partner_link_status" in value:
        import capo_networkmanager.types.sse_connect_partner_link_status

        out["PartnerLinkStatus"] = (
            capo_networkmanager.types.sse_connect_partner_link_status.serialize_json(
                value["partner_link_status"]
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


def deserialize_json(data: dict) -> SseConnect:
    out: SseConnect = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    if data.get("SseConnectArn") is not None:
        out["sse_connect_arn"] = data["SseConnectArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("SseRegions") is not None:
        import capo_networkmanager.types.sse_region_list

        out["sse_regions"] = capo_networkmanager.types.sse_region_list.deserialize_json(
            data["SseRegions"]
        )
    if data.get("AttachmentRegions") is not None:
        import capo_networkmanager.types.sse_connect_attachment_region_list

        out["attachment_regions"] = (
            capo_networkmanager.types.sse_connect_attachment_region_list.deserialize_json(
                data["AttachmentRegions"]
            )
        )
    if data.get("SseVendor") is not None:
        out["sse_vendor"] = data["SseVendor"]
    if data.get("State") is not None:
        import capo_networkmanager.types.sse_connect_state

        out["state"] = capo_networkmanager.types.sse_connect_state.deserialize_json(
            data["State"]
        )
    if data.get("PartnerLinkStatus") is not None:
        import capo_networkmanager.types.sse_connect_partner_link_status

        out["partner_link_status"] = (
            capo_networkmanager.types.sse_connect_partner_link_status.deserialize_json(
                data["PartnerLinkStatus"]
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
