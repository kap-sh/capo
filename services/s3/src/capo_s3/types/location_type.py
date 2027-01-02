"""Generated from Smithy shape ``com.amazonaws.s3#LocationType``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

LocationType: TypeAlias = Literal[
    "AvailabilityZone",
    "LocalZone",
]


# --- restXml ser/de ---
def _to_xml_text(value: LocationType) -> str:
    return value


def _from_xml_text(text: str) -> LocationType:
    return cast(LocationType, text)


def _serialize_xml(value: LocationType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> LocationType:
    return _from_xml_text(el.text or "")
