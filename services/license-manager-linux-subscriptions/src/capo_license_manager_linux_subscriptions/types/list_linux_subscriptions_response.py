"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#ListLinuxSubscriptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.subscription_list


class ListLinuxSubscriptionsResponse(TypedDict, closed=True):
    subscriptions: NotRequired[
        "capo_license_manager_linux_subscriptions.types.subscription_list.SubscriptionList"
    ]
    """<p>An array that contains subscription objects.</p>"""
    next_token: NotRequired["str"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLinuxSubscriptionsResponse:
    out: ListLinuxSubscriptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Subscriptions") is not None:
        import capo_license_manager_linux_subscriptions.types.subscription_list

        out["subscriptions"] = (
            capo_license_manager_linux_subscriptions.types.subscription_list._deserialize_json(
                data["Subscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
