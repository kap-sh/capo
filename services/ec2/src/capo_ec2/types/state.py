"""Generated from Smithy shape ``com.amazonaws.ec2#State``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

State: TypeAlias = Literal[
    "PendingAcceptance",
    "Pending",
    "Available",
    "Deleting",
    "Deleted",
    "Rejected",
    "Failed",
    "Expired",
    "Partial",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> State:
    return cast(State, text)


def _deserialize_ec2_query(el: Element) -> State:
    return _from_ec2_query_text(el.text or "")
