"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SecondaryNetworkState:
    return cast(SecondaryNetworkState, text)


def _deserialize_ec2_query(el: Element) -> SecondaryNetworkState:
    return _from_ec2_query_text(el.text or "")
