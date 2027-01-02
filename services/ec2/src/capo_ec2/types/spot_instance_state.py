"""Generated from Smithy shape ``com.amazonaws.ec2#SpotInstanceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SpotInstanceState: TypeAlias = Literal[
    "open",
    "active",
    "closed",
    "cancelled",
    "failed",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SpotInstanceState:
    return cast(SpotInstanceState, text)


def _deserialize_ec2_query(el: Element) -> SpotInstanceState:
    return _from_ec2_query_text(el.text or "")
