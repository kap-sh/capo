"""Generated from Smithy shape ``com.amazonaws.securityagent#ListIntegrationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.integration_filter
    import capo_securityagent.types.max_results
    import capo_securityagent.types.next_token


class ListIntegrationsInput(TypedDict, closed=True):
    filter: NotRequired["capo_securityagent.types.integration_filter.IntegrationFilter"]
    """<p>A filter to apply to the list of integrations.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""
    max_results: NotRequired["capo_securityagent.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListIntegrationsInput) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_securityagent.types.integration_filter

        out["filter"] = capo_securityagent.types.integration_filter._serialize_json(
            value["filter"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
