"""Generated from Smithy shape ``com.amazonaws.securityhub#ListProviderTenantsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token
    import capo_securityhub.types.product_id


class ListProviderTenantsRequest(TypedDict, closed=True):
    product_id: NotRequired["capo_securityhub.types.product_id.ProductId"]
    """<p>Filters the results to tenants for the specified product.</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. Valid range is 1–100. The default value is 25.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token required for pagination. On your first call, set the value of this parameter to <code>NULL</code>. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. If you don't specify this parameter, the operation returns the first page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListProviderTenantsRequest) -> dict:
    out: dict = {}
    return out
