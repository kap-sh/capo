"""Generated from Smithy shape ``com.amazonaws.ec2#MembershipType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MembershipType: TypeAlias = Literal[
    "static",
    "igmp",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> MembershipType:
    return cast(MembershipType, text)


def _deserialize_ec2_query(el: Element) -> MembershipType:
    return _from_ec2_query_text(el.text or "")
