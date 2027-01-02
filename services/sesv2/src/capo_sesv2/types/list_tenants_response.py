"""Generated from Smithy shape ``com.amazonaws.sesv2#ListTenantsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.tenant_info_list


class ListTenantsResponse(TypedDict, closed=True):
    tenants: NotRequired["capo_sesv2.types.tenant_info_list.TenantInfoList"]
    """<p>An array that contains basic information about each tenant.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional tenants to list. To view additional tenants, issue another request to <code>ListTenants</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTenantsResponse:
    out: ListTenantsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tenants") is not None:
        import capo_sesv2.types.tenant_info_list

        out["tenants"] = capo_sesv2.types.tenant_info_list._deserialize_json(
            data["Tenants"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
