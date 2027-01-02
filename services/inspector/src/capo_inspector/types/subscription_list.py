"""Generated from Smithy shape ``com.amazonaws.inspector#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.subscription

SubscriptionList: TypeAlias = list["capo_inspector.types.subscription.Subscription"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubscriptionList:
    import capo_inspector.types.subscription

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.subscription._deserialize_aws_json_1_1(item))
    return out
