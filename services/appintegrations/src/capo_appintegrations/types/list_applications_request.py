"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListApplicationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.application_type
    import capo_appintegrations.types.max_results
    import capo_appintegrations.types.next_token


class ListApplicationsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_appintegrations.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per page.</p>"""
    application_type: NotRequired[
        "capo_appintegrations.types.application_type.ApplicationType"
    ]
    """<p>The type of application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListApplicationsRequest) -> dict:
    out: dict = {}
    return out
