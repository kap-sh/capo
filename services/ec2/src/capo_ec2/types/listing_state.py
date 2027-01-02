"""Generated from Smithy shape ``com.amazonaws.ec2#ListingState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ListingState: TypeAlias = Literal[
    "available",
    "sold",
    "cancelled",
    "pending",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ListingState:
    return cast(ListingState, text)


def _deserialize_ec2_query(el: Element) -> ListingState:
    return _from_ec2_query_text(el.text or "")
