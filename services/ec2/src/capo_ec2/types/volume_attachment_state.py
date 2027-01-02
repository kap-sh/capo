"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeAttachmentState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeAttachmentState: TypeAlias = Literal[
    "attaching",
    "attached",
    "detaching",
    "detached",
    "busy",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VolumeAttachmentState:
    return cast(VolumeAttachmentState, text)


def _deserialize_ec2_query(el: Element) -> VolumeAttachmentState:
    return _from_ec2_query_text(el.text or "")
