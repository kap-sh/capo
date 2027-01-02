"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateSubscriptionDefinitionVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_subscription
    import capo_greengrass.types.__string


class CreateSubscriptionDefinitionVersionRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    subscription_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the subscription definition."""
    subscriptions: NotRequired[
        "capo_greengrass.types.__list_of_subscription.__listOfSubscription"
    ]
    """A list of subscriptions."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSubscriptionDefinitionVersionRequest) -> dict:
    out: dict = {}
    if "subscriptions" in value:
        import capo_greengrass.types.__list_of_subscription

        out["Subscriptions"] = (
            capo_greengrass.types.__list_of_subscription._serialize_json(
                value["subscriptions"]
            )
        )
    return out
