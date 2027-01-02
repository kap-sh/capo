"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListRecommendersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_recommenders_request_max_results_integer
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.token


class ListRecommendersRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    max_results: NotRequired[
        "capo_customer_profiles.types.list_recommenders_request_max_results_integer.ListRecommendersRequestMaxResultsInteger"
    ]
    """<p>The maximum number of recommenders to return in the response. The default value is 100.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>A token received from a previous ListRecommenders call to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRecommendersRequest) -> dict:
    out: dict = {}
    return out
