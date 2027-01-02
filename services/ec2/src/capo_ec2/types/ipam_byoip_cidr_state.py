"""Generated from Smithy shape ``com.amazonaws.ec2#IpamByoipCidrState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The state of a BYOIP CIDR.</p>"""
IpamByoipCidrState: TypeAlias = Literal[
    "advertised",
    "deprovisioned",
    "failed-deprovision",
    "failed-provision",
    "pending-advertising",
    "pending-deprovision",
    "pending-provision",
    "pending-withdrawal",
    "provisioned",
    "provisioned-not-publicly-advertisable",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IpamByoipCidrState:
    return cast(IpamByoipCidrState, text)


def _deserialize_ec2_query(el: Element) -> IpamByoipCidrState:
    return _from_ec2_query_text(el.text or "")
