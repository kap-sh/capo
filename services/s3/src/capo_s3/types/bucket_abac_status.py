"""Generated from Smithy shape ``com.amazonaws.s3#BucketAbacStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

BucketAbacStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: BucketAbacStatus) -> str:
    return value


def _from_xml_text(text: str) -> BucketAbacStatus:
    return cast(BucketAbacStatus, text)


def _serialize_xml(value: BucketAbacStatus, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> BucketAbacStatus:
    return _from_xml_text(el.text or "")
