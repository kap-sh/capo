"""Generated from Smithy shape ``com.amazonaws.sesv2#ListResourceTenantsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.resource_tenant_metadata_list


class ListResourceTenantsResponse(TypedDict, closed=True):
    resource_tenants: NotRequired[
        "capo_sesv2.types.resource_tenant_metadata_list.ResourceTenantMetadataList"
    ]
    """<p>An array that contains information about each tenant associated with the resource.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional tenants to list. To view additional tenants, issue another request to <code>ListResourceTenants</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourceTenantsResponse:
    out: ListResourceTenantsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceTenants") is not None:
        import capo_sesv2.types.resource_tenant_metadata_list

        out["resource_tenants"] = (
            capo_sesv2.types.resource_tenant_metadata_list._deserialize_json(
                data["ResourceTenants"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
