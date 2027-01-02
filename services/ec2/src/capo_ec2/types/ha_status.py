"""Generated from Smithy shape ``com.amazonaws.ec2#HaStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

HaStatus: TypeAlias = Literal[
    "processing",
    "active",
    "standby",
    "invalid",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> HaStatus:
    return cast(HaStatus, text)


def _deserialize_ec2_query(el: Element) -> HaStatus:
    return _from_ec2_query_text(el.text or "")
