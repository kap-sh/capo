"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceEventWindowState: TypeAlias = Literal[
    "creating",
    "deleting",
    "active",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceEventWindowState:
    return cast(InstanceEventWindowState, text)


def _deserialize_ec2_query(el: Element) -> InstanceEventWindowState:
    return _from_ec2_query_text(el.text or "")
