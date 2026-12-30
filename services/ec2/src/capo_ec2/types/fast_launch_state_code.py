"""Generated from Smithy shape ``com.amazonaws.ec2#FastLaunchStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FastLaunchStateCode: TypeAlias = Literal[
    "enabling",
    "enabling-failed",
    "enabled",
    "enabled-failed",
    "disabling",
    "disabling-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> FastLaunchStateCode:
    return cast(FastLaunchStateCode, text)


def deserialize_ec2_query(el: Element) -> FastLaunchStateCode:
    return from_ec2_query_text(el.text or "")
