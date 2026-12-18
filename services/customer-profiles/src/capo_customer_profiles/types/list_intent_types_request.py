"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListIntentTypesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.list_intent_types_request_max_results_integer
    import capo_customer_profiles.types.token


class ListIntentTypesRequest(TypedDict, closed=True):
    intent_domain: NotRequired[
        "capo_customer_profiles.types.intent_domain.IntentDomain"
    ]
    """<p>The intent domain to return intent types for. If you don't specify a value, intent types for all intent domains are returned.</p>"""
    max_results: NotRequired[
        "capo_customer_profiles.types.list_intent_types_request_max_results_integer.ListIntentTypesRequestMaxResultsInteger"
    ]
    """<p>The maximum number of results to return per page. The value must be between 10 and 100. The default value is 10.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntentTypesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIntentTypesRequest:
    out: ListIntentTypesRequest = {}  # type: ignore[typeddict-item]
    if data.get("IntentDomain") is not None:
        import capo_customer_profiles.types.intent_domain

        out["intent_domain"] = (
            capo_customer_profiles.types.intent_domain.deserialize_json(
                data["IntentDomain"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
