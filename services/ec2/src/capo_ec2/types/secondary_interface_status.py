"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfaceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryInterfaceStatus: TypeAlias = Literal[
    "available",
    "in-use",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SecondaryInterfaceStatus:
    return cast(SecondaryInterfaceStatus, text)


def _deserialize_ec2_query(el: Element) -> SecondaryInterfaceStatus:
    return _from_ec2_query_text(el.text or "")
