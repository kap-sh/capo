"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ServiceState: TypeAlias = Literal[
    "Pending",
    "Available",
    "Deleting",
    "Deleted",
    "Failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ServiceState:
    return cast(ServiceState, text)


def _deserialize_ec2_query(el: Element) -> ServiceState:
    return _from_ec2_query_text(el.text or "")
