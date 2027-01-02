"""Generated from Smithy shape ``com.amazonaws.s3control#MFADeleteStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

MFADeleteStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> MFADeleteStatus:
    return cast(MFADeleteStatus, text)


def _deserialize_xml(el: Element) -> MFADeleteStatus:
    return _from_xml_text(el.text or "")
