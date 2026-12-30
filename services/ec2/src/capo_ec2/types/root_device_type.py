"""Generated from Smithy shape ``com.amazonaws.ec2#RootDeviceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RootDeviceType: TypeAlias = Literal[
    "ebs",
    "instance-store",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RootDeviceType:
    return cast(RootDeviceType, text)


def deserialize_ec2_query(el: Element) -> RootDeviceType:
    return from_ec2_query_text(el.text or "")
