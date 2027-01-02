"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotInstanceRequestState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CancelSpotInstanceRequestState: TypeAlias = Literal[
    "active",
    "open",
    "closed",
    "cancelled",
    "completed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CancelSpotInstanceRequestState:
    return cast(CancelSpotInstanceRequestState, text)


def _deserialize_ec2_query(el: Element) -> CancelSpotInstanceRequestState:
    return _from_ec2_query_text(el.text or "")
