"""Generated from Smithy shape ``com.amazonaws.ec2#IpSource``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpSource: TypeAlias = Literal[
    "amazon",
    "byoip",
    "none",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpSource:
    return cast(IpSource, text)


def _deserialize_ec2_query(el: Element) -> IpSource:
    return _from_ec2_query_text(el.text or "")
