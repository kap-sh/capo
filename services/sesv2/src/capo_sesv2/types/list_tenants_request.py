"""Generated from Smithy shape ``com.amazonaws.sesv2#ListTenantsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.list_tenants_filter
    import capo_sesv2.types.max_items
    import capo_sesv2.types.next_token


class ListTenantsRequest(TypedDict, closed=True):
    filter: NotRequired["capo_sesv2.types.list_tenants_filter.ListTenantsFilter"]
    """<p>An object that contains filters to apply when listing tenants. You can filter by a substring of the tenant name or by sending status.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A token returned from a previous call to <code>ListTenants</code> to indicate the position in the list of tenants.</p>"""
    page_size: NotRequired["capo_sesv2.types.max_items.MaxItems"]
    """<p>The number of results to show in a single call to <code>ListTenants</code>. If the number of results is larger than the number you specified in this parameter, then the response includes a <code>NextToken</code> element, which you can use to obtain additional results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTenantsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_sesv2.types.list_tenants_filter

        out["Filter"] = capo_sesv2.types.list_tenants_filter._serialize_json(
            value["filter"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    return out
