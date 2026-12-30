"""Generated from Smithy shape ``com.amazonaws.ec2#DatafeedSubscriptionState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DatafeedSubscriptionState: TypeAlias = Literal[
    "Active",
    "Inactive",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> DatafeedSubscriptionState:
    return cast(DatafeedSubscriptionState, text)


def deserialize_ec2_query(el: Element) -> DatafeedSubscriptionState:
    return from_ec2_query_text(el.text or "")
