"""Generated from Smithy shape ``com.amazonaws.s3#MFADeleteStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

MFADeleteStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> MFADeleteStatus:
    return cast(MFADeleteStatus, text)


def deserialize_xml(el: Element) -> MFADeleteStatus:
    return from_xml_text(el.text or "")
