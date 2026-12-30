"""Generated from Smithy shape ``com.amazonaws.ec2#ImageBlockPublicAccessDisabledState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ImageBlockPublicAccessDisabledState: TypeAlias = Literal["unblocked",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ImageBlockPublicAccessDisabledState:
    return cast(ImageBlockPublicAccessDisabledState, text)


def deserialize_ec2_query(el: Element) -> ImageBlockPublicAccessDisabledState:
    return from_ec2_query_text(el.text or "")
