"""Generated from Smithy shape ``com.amazonaws.ec2#AllowedImagesSettingsDisabledState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllowedImagesSettingsDisabledState: TypeAlias = Literal["disabled",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AllowedImagesSettingsDisabledState:
    return cast(AllowedImagesSettingsDisabledState, text)


def deserialize_ec2_query(el: Element) -> AllowedImagesSettingsDisabledState:
    return from_ec2_query_text(el.text or "")
