"""Generated from Smithy shape ``com.amazonaws.ec2#ImageTypeValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ImageTypeValues: TypeAlias = Literal[
    "machine",
    "kernel",
    "ramdisk",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ImageTypeValues:
    return cast(ImageTypeValues, text)


def deserialize_ec2_query(el: Element) -> ImageTypeValues:
    return from_ec2_query_text(el.text or "")
