"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaImageStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FpgaImageStateCode: TypeAlias = Literal[
    "pending",
    "failed",
    "available",
    "unavailable",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FpgaImageStateCode:
    return cast(FpgaImageStateCode, text)


def _deserialize_ec2_query(el: Element) -> FpgaImageStateCode:
    return _from_ec2_query_text(el.text or "")
