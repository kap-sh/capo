"""Generated from Smithy shape ``com.amazonaws.ec2#InterfaceProtocolType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InterfaceProtocolType: TypeAlias = Literal[
    "VLAN",
    "GRE",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InterfaceProtocolType:
    return cast(InterfaceProtocolType, text)


def _deserialize_ec2_query(el: Element) -> InterfaceProtocolType:
    return _from_ec2_query_text(el.text or "")
