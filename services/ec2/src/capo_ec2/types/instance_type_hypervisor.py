"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceTypeHypervisor``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceTypeHypervisor: TypeAlias = Literal[
    "nitro",
    "xen",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceTypeHypervisor:
    return cast(InstanceTypeHypervisor, text)


def _deserialize_ec2_query(el: Element) -> InstanceTypeHypervisor:
    return _from_ec2_query_text(el.text or "")
