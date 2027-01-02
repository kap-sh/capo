"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceMetadataOptionsState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceMetadataOptionsState: TypeAlias = Literal[
    "pending",
    "applied",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InstanceMetadataOptionsState:
    return cast(InstanceMetadataOptionsState, text)


def _deserialize_ec2_query(el: Element) -> InstanceMetadataOptionsState:
    return _from_ec2_query_text(el.text or "")
