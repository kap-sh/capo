"""Generated from Smithy shape ``com.amazonaws.s3#UseSourceMultiRegionKeyStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

UseSourceMultiRegionKeyStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: UseSourceMultiRegionKeyStatus) -> str:
    return value


def _from_xml_text(text: str) -> UseSourceMultiRegionKeyStatus:
    return cast(UseSourceMultiRegionKeyStatus, text)


def _serialize_xml(
    value: UseSourceMultiRegionKeyStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> UseSourceMultiRegionKeyStatus:
    return _from_xml_text(el.text or "")
