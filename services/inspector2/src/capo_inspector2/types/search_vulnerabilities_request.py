"""Generated from Smithy shape ``com.amazonaws.inspector2#SearchVulnerabilitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.next_token
    import capo_inspector2.types.search_vulnerabilities_filter_criteria


class SearchVulnerabilitiesRequest(TypedDict, closed=True):
    filter_criteria: "capo_inspector2.types.search_vulnerabilities_filter_criteria.SearchVulnerabilitiesFilterCriteria"
    """<p>The criteria used to filter the results of a vulnerability search.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the <code>NextToken</code> value returned from the previous request to continue listing results after the first page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchVulnerabilitiesRequest) -> dict:
    out: dict = {}
    import capo_inspector2.types.search_vulnerabilities_filter_criteria

    out["filterCriteria"] = (
        capo_inspector2.types.search_vulnerabilities_filter_criteria._serialize_json(
            value["filter_criteria"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
