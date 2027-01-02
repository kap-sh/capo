"""Generated from Smithy shape ``com.amazonaws.s3control#OwnerOverride``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

OwnerOverride: TypeAlias = Literal["Destination",]


# --- restXml ser/de ---
def _to_xml_text(value: OwnerOverride) -> str:
    return value


def _from_xml_text(text: str) -> OwnerOverride:
    return cast(OwnerOverride, text)


def _serialize_xml(value: OwnerOverride, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OwnerOverride:
    return _from_xml_text(el.text or "")
