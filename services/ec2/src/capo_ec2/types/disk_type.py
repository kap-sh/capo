"""Generated from Smithy shape ``com.amazonaws.ec2#DiskType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DiskType: TypeAlias = Literal[
    "hdd",
    "ssd",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> DiskType:
    return cast(DiskType, text)


def _deserialize_ec2_query(el: Element) -> DiskType:
    return _from_ec2_query_text(el.text or "")
