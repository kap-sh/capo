"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceLifecycleType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceLifecycleType: TypeAlias = Literal[
    "spot",
    "scheduled",
    "capacity-block",
    "interruptible-capacity-reservation",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceLifecycleType:
    return cast(InstanceLifecycleType, text)


def _deserialize_ec2_query(el: Element) -> InstanceLifecycleType:
    return _from_ec2_query_text(el.text or "")
