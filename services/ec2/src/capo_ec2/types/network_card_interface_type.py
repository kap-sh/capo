"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkCardInterfaceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NetworkCardInterfaceType: TypeAlias = Literal[
    "interface",
    "efa",
    "efa-only",
    "secondary",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NetworkCardInterfaceType:
    return cast(NetworkCardInterfaceType, text)


def _deserialize_ec2_query(el: Element) -> NetworkCardInterfaceType:
    return _from_ec2_query_text(el.text or "")
