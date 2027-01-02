"""Generated from Smithy shape ``com.amazonaws.ec2#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.subscription

SubscriptionList: TypeAlias = list["capo_ec2.types.subscription.Subscription"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SubscriptionList:
    import capo_ec2.types.subscription

    out: SubscriptionList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.subscription._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SubscriptionList:
    import capo_ec2.types.subscription

    out: SubscriptionList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.subscription._deserialize_ec2_query(child))
    return out
