"""Generated from Smithy shape ``com.amazonaws.securitylake#SubscriberResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.subscriber_resource

SubscriberResourceList: TypeAlias = list[
    "capo_securitylake.types.subscriber_resource.SubscriberResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriberResourceList:
    import capo_securitylake.types.subscriber_resource

    out: SubscriberResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securitylake.types.subscriber_resource._deserialize_json(item))
    return out
