"""Generated from Smithy shape ``com.amazonaws.ec2#IpamManagementState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamManagementState: TypeAlias = Literal[
    "managed",
    "unmanaged",
    "ignored",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamManagementState:
    return cast(IpamManagementState, text)


def _deserialize_ec2_query(el: Element) -> IpamManagementState:
    return _from_ec2_query_text(el.text or "")
