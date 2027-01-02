"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicyManagedBy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPolicyManagedBy: TypeAlias = Literal[
    "account",
    "delegated-administrator-for-ipam",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamPolicyManagedBy:
    return cast(IpamPolicyManagedBy, text)


def _deserialize_ec2_query(el: Element) -> IpamPolicyManagedBy:
    return _from_ec2_query_text(el.text or "")
