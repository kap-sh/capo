"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NetworkInterfaceStatus: TypeAlias = Literal[
    "available",
    "associated",
    "attaching",
    "in-use",
    "detaching",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NetworkInterfaceStatus:
    return cast(NetworkInterfaceStatus, text)


def _deserialize_ec2_query(el: Element) -> NetworkInterfaceStatus:
    return _from_ec2_query_text(el.text or "")
