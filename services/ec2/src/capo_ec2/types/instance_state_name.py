"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStateName``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceStateName: TypeAlias = Literal[
    "pending",
    "running",
    "shutting-down",
    "terminated",
    "stopping",
    "stopped",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceStateName:
    return cast(InstanceStateName, text)


def _deserialize_ec2_query(el: Element) -> InstanceStateName:
    return _from_ec2_query_text(el.text or "")
