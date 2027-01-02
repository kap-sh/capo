"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfSubscription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.subscription

__listOfSubscription: TypeAlias = list[
    "capo_greengrass.types.subscription.Subscription"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSubscription) -> list:
    import capo_greengrass.types.subscription

    out: list = []
    for item in value:
        out.append(capo_greengrass.types.subscription._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfSubscription:
    import capo_greengrass.types.subscription

    out: __listOfSubscription = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.subscription._deserialize_json(item))
    return out
