"""Generated from Smithy shape ``com.amazonaws.taxsettings#ListTaxExemptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.max_results
    import capo_taxsettings.types.pagination_token_string


class ListTaxExemptionsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_taxsettings.types.max_results.MaxResults"]
    """<p>The number of results you want in one response. </p>"""
    next_token: NotRequired[
        "capo_taxsettings.types.pagination_token_string.PaginationTokenString"
    ]
    """<p>The token to retrieve the next set of results. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTaxExemptionsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
