"""Generated from Smithy shape ``com.amazonaws.greengrass#SubscriptionDefinitionVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_subscription


class SubscriptionDefinitionVersion(TypedDict, closed=True):
    subscriptions: NotRequired[
        "capo_greengrass.types.__list_of_subscription.__listOfSubscription"
    ]
    """A list of subscriptions."""


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionDefinitionVersion) -> dict:
    out: dict = {}
    if "subscriptions" in value:
        import capo_greengrass.types.__list_of_subscription

        out["Subscriptions"] = (
            capo_greengrass.types.__list_of_subscription._serialize_json(
                value["subscriptions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SubscriptionDefinitionVersion:
    out: SubscriptionDefinitionVersion = {}  # type: ignore[typeddict-item]
    if data.get("Subscriptions") is not None:
        import capo_greengrass.types.__list_of_subscription

        out["subscriptions"] = (
            capo_greengrass.types.__list_of_subscription._deserialize_json(
                data["Subscriptions"]
            )
        )
    return out
