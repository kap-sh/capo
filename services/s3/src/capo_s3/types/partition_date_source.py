"""Generated from Smithy shape ``com.amazonaws.s3#PartitionDateSource``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

PartitionDateSource: TypeAlias = Literal[
    "EventTime",
    "DeliveryTime",
]


# --- restXml ser/de ---
def _to_xml_text(value: PartitionDateSource) -> str:
    return value


def _from_xml_text(text: str) -> PartitionDateSource:
    return cast(PartitionDateSource, text)


def _serialize_xml(value: PartitionDateSource, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> PartitionDateSource:
    return _from_xml_text(el.text or "")
