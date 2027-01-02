"""Generated from Smithy shape ``com.amazonaws.securityhub#ListEnabledProductsForImportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.product_subscription_arn_list


class ListEnabledProductsForImportResponse(TypedDict, closed=True):
    product_subscriptions: NotRequired[
        "capo_securityhub.types.product_subscription_arn_list.ProductSubscriptionArnList"
    ]
    """<p>The list of ARNs for the resources that represent your subscriptions to products. </p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnabledProductsForImportResponse:
    out: ListEnabledProductsForImportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProductSubscriptions") is not None:
        import capo_securityhub.types.product_subscription_arn_list

        out["product_subscriptions"] = (
            capo_securityhub.types.product_subscription_arn_list._deserialize_json(
                data["ProductSubscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
