"""Generated from Smithy shape ``com.amazonaws.sns#SubscriptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.subscription

SubscriptionsList: TypeAlias = list["capo_sns.types.subscription.Subscription"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SubscriptionsList:
    import capo_sns.types.subscription

    out: SubscriptionsList = []
    for child in el.findall("member"):
        out.append(capo_sns.types.subscription._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SubscriptionsList:
    import capo_sns.types.subscription

    out: SubscriptionsList = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.subscription._deserialize_query(child))
    return out
