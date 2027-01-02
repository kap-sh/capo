"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceHealthStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceHealthStatus: TypeAlias = Literal[
    "healthy",
    "unhealthy",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceHealthStatus:
    return cast(InstanceHealthStatus, text)


def _deserialize_ec2_query(el: Element) -> InstanceHealthStatus:
    return _from_ec2_query_text(el.text or "")
