"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListAvailableModulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.subscription_type


class ListAvailableModulesRequest(TypedDict, closed=True):
    subscription_type: NotRequired[
        "capo_rtbfabric.types.subscription_type.SubscriptionType"
    ]
    """<p>Lists only modules that you have access to this way.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results for each page, from 1 to 10. The default is 10.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAvailableModulesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAvailableModulesRequest:
    out: ListAvailableModulesRequest = {}  # type: ignore[typeddict-item]
    if data.get("subscriptionType") is not None:
        import capo_rtbfabric.types.subscription_type

        out["subscription_type"] = (
            capo_rtbfabric.types.subscription_type.deserialize_json(
                data["subscriptionType"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
