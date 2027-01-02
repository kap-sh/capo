"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstanceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReservedInstanceState: TypeAlias = Literal[
    "payment-pending",
    "active",
    "payment-failed",
    "retired",
    "queued",
    "queued-deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ReservedInstanceState:
    return cast(ReservedInstanceState, text)


def _deserialize_ec2_query(el: Element) -> ReservedInstanceState:
    return _from_ec2_query_text(el.text or "")
