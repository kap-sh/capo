"""Generated from Smithy shape ``com.amazonaws.ec2#AsnState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AsnState: TypeAlias = Literal[
    "deprovisioned",
    "failed-deprovision",
    "failed-provision",
    "pending-deprovision",
    "pending-provision",
    "provisioned",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AsnState:
    return cast(AsnState, text)


def _deserialize_ec2_query(el: Element) -> AsnState:
    return _from_ec2_query_text(el.text or "")
