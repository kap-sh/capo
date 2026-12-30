"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceBootModeValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceBootModeValues: TypeAlias = Literal[
    "legacy-bios",
    "uefi",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> InstanceBootModeValues:
    return cast(InstanceBootModeValues, text)


def deserialize_ec2_query(el: Element) -> InstanceBootModeValues:
    return from_ec2_query_text(el.text or "")
