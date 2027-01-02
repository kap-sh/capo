"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#ListRegisteredSubscriptionProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.registered_subscription_provider_list


class ListRegisteredSubscriptionProvidersResponse(TypedDict, closed=True):
    registered_subscription_providers: NotRequired[
        "capo_license_manager_linux_subscriptions.types.registered_subscription_provider_list.RegisteredSubscriptionProviderList"
    ]
    """<p>The list of BYOL registration resources that fit the criteria you specified in the request.</p>"""
    next_token: NotRequired["str"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRegisteredSubscriptionProvidersResponse:
    out: ListRegisteredSubscriptionProvidersResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegisteredSubscriptionProviders") is not None:
        import capo_license_manager_linux_subscriptions.types.registered_subscription_provider_list

        out["registered_subscription_providers"] = (
            capo_license_manager_linux_subscriptions.types.registered_subscription_provider_list._deserialize_json(
                data["RegisteredSubscriptionProviders"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
