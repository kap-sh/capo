"""Generated from Smithy shape ``com.amazonaws.ec2#ListingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ListingStatus: TypeAlias = Literal[
    "active",
    "pending",
    "cancelled",
    "closed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ListingStatus:
    return cast(ListingStatus, text)


def _deserialize_ec2_query(el: Element) -> ListingStatus:
    return _from_ec2_query_text(el.text or "")
