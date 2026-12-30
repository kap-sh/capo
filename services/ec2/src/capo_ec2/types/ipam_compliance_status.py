"""Generated from Smithy shape ``com.amazonaws.ec2#IpamComplianceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamComplianceStatus: TypeAlias = Literal[
    "compliant",
    "noncompliant",
    "unmanaged",
    "ignored",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamComplianceStatus:
    return cast(IpamComplianceStatus, text)


def deserialize_ec2_query(el: Element) -> IpamComplianceStatus:
    return from_ec2_query_text(el.text or "")
