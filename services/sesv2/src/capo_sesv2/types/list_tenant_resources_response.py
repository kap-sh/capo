"""Generated from Smithy shape ``com.amazonaws.sesv2#ListTenantResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.tenant_resource_list


class ListTenantResourcesResponse(TypedDict, closed=True):
    tenant_resources: NotRequired[
        "capo_sesv2.types.tenant_resource_list.TenantResourceList"
    ]
    """<p>An array that contains information about each resource associated with the tenant.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional resources to list. To view additional resources, issue another request to <code>ListTenantResources</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTenantResourcesResponse:
    out: ListTenantResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TenantResources") is not None:
        import capo_sesv2.types.tenant_resource_list

        out["tenant_resources"] = (
            capo_sesv2.types.tenant_resource_list._deserialize_json(
                data["TenantResources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
