"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolCidrState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolCidrState: TypeAlias = Literal[
    "pending-provision",
    "provisioned",
    "failed-provision",
    "pending-deprovision",
    "deprovisioned",
    "failed-deprovision",
    "pending-import",
    "failed-import",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamPoolCidrState:
    return cast(IpamPoolCidrState, text)


def deserialize_ec2_query(el: Element) -> IpamPoolCidrState:
    return from_ec2_query_text(el.text or "")
