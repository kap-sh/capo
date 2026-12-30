"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "modify-in-progress",
    "modify-complete",
    "modify-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
    "isolate-in-progress",
    "isolate-complete",
    "restore-in-progress",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamPoolState:
    return cast(IpamPoolState, text)


def deserialize_ec2_query(el: Element) -> IpamPoolState:
    return from_ec2_query_text(el.text or "")
