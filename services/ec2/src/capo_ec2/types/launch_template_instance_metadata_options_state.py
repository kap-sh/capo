"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMetadataOptionsState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LaunchTemplateInstanceMetadataOptionsState: TypeAlias = Literal[
    "pending",
    "applied",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> LaunchTemplateInstanceMetadataOptionsState:
    return cast(LaunchTemplateInstanceMetadataOptionsState, text)


def deserialize_ec2_query(el: Element) -> LaunchTemplateInstanceMetadataOptionsState:
    return from_ec2_query_text(el.text or "")
