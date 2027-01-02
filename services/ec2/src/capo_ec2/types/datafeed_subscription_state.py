"""Generated from Smithy shape ``com.amazonaws.ec2#DatafeedSubscriptionState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DatafeedSubscriptionState: TypeAlias = Literal[
    "Active",
    "Inactive",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> DatafeedSubscriptionState:
    return cast(DatafeedSubscriptionState, text)


def _deserialize_ec2_query(el: Element) -> DatafeedSubscriptionState:
    return _from_ec2_query_text(el.text or "")
