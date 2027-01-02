"""Generated from Smithy shape ``com.amazonaws.ec2#ImageTypeValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ImageTypeValues: TypeAlias = Literal[
    "machine",
    "kernel",
    "ramdisk",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ImageTypeValues:
    return cast(ImageTypeValues, text)


def _deserialize_ec2_query(el: Element) -> ImageTypeValues:
    return _from_ec2_query_text(el.text or "")
