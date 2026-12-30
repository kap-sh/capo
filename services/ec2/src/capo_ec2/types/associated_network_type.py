"""Generated from Smithy shape ``com.amazonaws.ec2#AssociatedNetworkType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AssociatedNetworkType: TypeAlias = Literal["vpc",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AssociatedNetworkType:
    return cast(AssociatedNetworkType, text)


def deserialize_ec2_query(el: Element) -> AssociatedNetworkType:
    return from_ec2_query_text(el.text or "")
