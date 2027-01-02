"""Generated from Smithy shape ``com.amazonaws.sesv2#ResourceTenantMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name
    import capo_sesv2.types.tenant_id
    import capo_sesv2.types.tenant_name
    import capo_sesv2.types.timestamp


class ResourceTenantMetadata(TypedDict, closed=True):
    tenant_name: NotRequired["capo_sesv2.types.tenant_name.TenantName"]
    """<p>The name of the tenant associated with the resource.</p>"""
    tenant_id: NotRequired["capo_sesv2.types.tenant_id.TenantId"]
    """<p>A unique identifier for the tenant associated with the resource.</p>"""
    resource_arn: NotRequired[
        "capo_sesv2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    associated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The date and time when the resource was associated with the tenant.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceTenantMetadata:
    out: ResourceTenantMetadata = {}  # type: ignore[typeddict-item]
    if data.get("TenantName") is not None:
        out["tenant_name"] = data["TenantName"]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("AssociatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["associated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["AssociatedTimestamp"]
        )
    return out
