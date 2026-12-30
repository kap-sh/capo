"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceLifecycle``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceLifecycle: TypeAlias = Literal[
    "spot",
    "on-demand",
    "interruptible-capacity-reservation",
    "capacity-block",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> InstanceLifecycle:
    return cast(InstanceLifecycle, text)


def deserialize_ec2_query(el: Element) -> InstanceLifecycle:
    return from_ec2_query_text(el.text or "")
