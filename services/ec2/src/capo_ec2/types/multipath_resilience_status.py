"""Generated from Smithy shape ``com.amazonaws.ec2#MultipathResilienceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MultipathResilienceStatus: TypeAlias = Literal[
    "pending",
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> MultipathResilienceStatus:
    return cast(MultipathResilienceStatus, text)


def deserialize_ec2_query(el: Element) -> MultipathResilienceStatus:
    return from_ec2_query_text(el.text or "")
