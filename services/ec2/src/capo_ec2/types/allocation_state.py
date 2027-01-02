"""Generated from Smithy shape ``com.amazonaws.ec2#AllocationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllocationState: TypeAlias = Literal[
    "available",
    "under-assessment",
    "permanent-failure",
    "released",
    "released-permanent-failure",
    "pending",
    "configuring",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AllocationState:
    return cast(AllocationState, text)


def _deserialize_ec2_query(el: Element) -> AllocationState:
    return _from_ec2_query_text(el.text or "")
