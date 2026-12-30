"""Generated from Smithy shape ``com.amazonaws.ec2#DeviceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DeviceType: TypeAlias = Literal[
    "ebs",
    "instance-store",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> DeviceType:
    return cast(DeviceType, text)


def deserialize_ec2_query(el: Element) -> DeviceType:
    return from_ec2_query_text(el.text or "")
