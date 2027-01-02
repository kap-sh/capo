"""Generated from Smithy shape ``com.amazonaws.ec2#BootModeType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

BootModeType: TypeAlias = Literal[
    "legacy-bios",
    "uefi",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> BootModeType:
    return cast(BootModeType, text)


def _deserialize_ec2_query(el: Element) -> BootModeType:
    return _from_ec2_query_text(el.text or "")
