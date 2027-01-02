"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsSubscriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_subscription

StandardsSubscriptions: TypeAlias = list[
    "capo_securityhub.types.standards_subscription.StandardsSubscription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StandardsSubscriptions:
    import capo_securityhub.types.standards_subscription

    out: StandardsSubscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.standards_subscription._deserialize_json(item)
        )
    return out
