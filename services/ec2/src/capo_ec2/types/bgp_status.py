"""Generated from Smithy shape ``com.amazonaws.ec2#BgpStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

BgpStatus: TypeAlias = Literal[
    "up",
    "down",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> BgpStatus:
    return cast(BgpStatus, text)


def _deserialize_ec2_query(el: Element) -> BgpStatus:
    return _from_ec2_query_text(el.text or "")
