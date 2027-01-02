"""Generated from Smithy shape ``com.amazonaws.ec2#RootDeviceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RootDeviceType: TypeAlias = Literal[
    "ebs",
    "instance-store",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RootDeviceType:
    return cast(RootDeviceType, text)


def _deserialize_ec2_query(el: Element) -> RootDeviceType:
    return _from_ec2_query_text(el.text or "")
