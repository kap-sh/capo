"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateTenantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name
    import capo_sesv2.types.sending_status
    import capo_sesv2.types.tag_list
    import capo_sesv2.types.tenant_id
    import capo_sesv2.types.tenant_name
    import capo_sesv2.types.tenant_suppression_attributes
    import capo_sesv2.types.timestamp


class CreateTenantResponse(TypedDict, closed=True):
    tenant_name: NotRequired["capo_sesv2.types.tenant_name.TenantName"]
    """<p>The name of the tenant.</p>"""
    tenant_id: NotRequired["capo_sesv2.types.tenant_id.TenantId"]
    """<p>A unique identifier for the tenant.</p>"""
    tenant_arn: NotRequired["capo_sesv2.types.amazon_resource_name.AmazonResourceName"]
    """<p>The Amazon Resource Name (ARN) of the tenant.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The date and time when the tenant was created.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) associated with the tenant.</p>"""
    sending_status: NotRequired["capo_sesv2.types.sending_status.SendingStatus"]
    """<p>The status of email sending capability for the tenant.</p>"""
    suppression_attributes: NotRequired[
        "capo_sesv2.types.tenant_suppression_attributes.TenantSuppressionAttributes"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTenantResponse:
    out: CreateTenantResponse = {}  # type: ignore[typeddict-item]
    if data.get("TenantName") is not None:
        out["tenant_name"] = data["TenantName"]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("TenantArn") is not None:
        out["tenant_arn"] = data["TenantArn"]
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("Tags") is not None:
        import capo_sesv2.types.tag_list

        out["tags"] = capo_sesv2.types.tag_list._deserialize_json(data["Tags"])
    if data.get("SendingStatus") is not None:
        import capo_sesv2.types.sending_status

        out["sending_status"] = capo_sesv2.types.sending_status._deserialize_json(
            data["SendingStatus"]
        )
    if data.get("SuppressionAttributes") is not None:
        import capo_sesv2.types.tenant_suppression_attributes

        out["suppression_attributes"] = (
            capo_sesv2.types.tenant_suppression_attributes._deserialize_json(
                data["SuppressionAttributes"]
            )
        )
    return out
