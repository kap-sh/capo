"""Generated from Smithy shape ``com.amazonaws.ec2#IpamDiscoveryFailureCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamDiscoveryFailureCode: TypeAlias = Literal[
    "assume-role-failure",
    "throttling-failure",
    "unauthorized-failure",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamDiscoveryFailureCode:
    return cast(IpamDiscoveryFailureCode, text)


def _deserialize_ec2_query(el: Element) -> IpamDiscoveryFailureCode:
    return _from_ec2_query_text(el.text or "")
