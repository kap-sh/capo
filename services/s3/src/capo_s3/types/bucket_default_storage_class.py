"""Generated from Smithy shape ``com.amazonaws.s3#BucketDefaultStorageClass``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

BucketDefaultStorageClass: TypeAlias = Literal[
    "STANDARD",
    "INTELLIGENT_TIERING",
]


# --- restXml ser/de ---
def _to_xml_text(value: BucketDefaultStorageClass) -> str:
    return value


def _from_xml_text(text: str) -> BucketDefaultStorageClass:
    return cast(BucketDefaultStorageClass, text)


def _serialize_xml(value: BucketDefaultStorageClass, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> BucketDefaultStorageClass:
    return _from_xml_text(el.text or "")
