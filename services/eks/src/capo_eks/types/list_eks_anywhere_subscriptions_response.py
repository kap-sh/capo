"""Generated from Smithy shape ``com.amazonaws.eks#ListEksAnywhereSubscriptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.eks_anywhere_subscription_list
    import capo_eks.types.string


class ListEksAnywhereSubscriptionsResponse(TypedDict, closed=True):
    subscriptions: NotRequired[
        "capo_eks.types.eks_anywhere_subscription_list.EksAnywhereSubscriptionList"
    ]
    """<p>A list of all subscription objects in the region, filtered by includeStatus and paginated by nextToken and maxResults.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The nextToken value to include in a future ListEksAnywhereSubscriptions request. When the results of a ListEksAnywhereSubscriptions request exceed maxResults, you can use this value to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEksAnywhereSubscriptionsResponse:
    out: ListEksAnywhereSubscriptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriptions") is not None:
        import capo_eks.types.eks_anywhere_subscription_list

        out["subscriptions"] = (
            capo_eks.types.eks_anywhere_subscription_list._deserialize_json(
                data["subscriptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
