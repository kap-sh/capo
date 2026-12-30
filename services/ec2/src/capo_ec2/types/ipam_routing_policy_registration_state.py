"""Generated from Smithy shape ``com.amazonaws.ec2#IpamRoutingPolicyRegistrationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The state of a routing policy registration.</p>"""
IpamRoutingPolicyRegistrationState: TypeAlias = Literal[
    "pending-activate",
    "activate-failed",
    "create-in-progress",
    "create-complete",
    "update-in-progress",
    "update-complete",
    "delete-in-progress",
    "delete-complete",
    "disable-complete",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> IpamRoutingPolicyRegistrationState:
    return cast(IpamRoutingPolicyRegistrationState, text)


def deserialize_ec2_query(el: Element) -> IpamRoutingPolicyRegistrationState:
    return from_ec2_query_text(el.text or "")
