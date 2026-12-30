"""Generated from Smithy shape ``com.amazonaws.ec2#VpnStaticRouteSource``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnStaticRouteSource: TypeAlias = Literal["Static",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VpnStaticRouteSource:
    return cast(VpnStaticRouteSource, text)


def deserialize_ec2_query(el: Element) -> VpnStaticRouteSource:
    return from_ec2_query_text(el.text or "")
