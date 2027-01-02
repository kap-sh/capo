"""Generated from Smithy shape ``com.amazonaws.ec2#AttachmentLimitType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AttachmentLimitType: TypeAlias = Literal[
    "shared",
    "dedicated",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AttachmentLimitType:
    return cast(AttachmentLimitType, text)


def _deserialize_ec2_query(el: Element) -> AttachmentLimitType:
    return _from_ec2_query_text(el.text or "")
