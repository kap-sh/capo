"""Generated from Smithy shape ``com.amazonaws.ec2#AttachmentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AttachmentStatus: TypeAlias = Literal[
    "attaching",
    "attached",
    "detaching",
    "detached",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AttachmentStatus:
    return cast(AttachmentStatus, text)


def _deserialize_ec2_query(el: Element) -> AttachmentStatus:
    return _from_ec2_query_text(el.text or "")
