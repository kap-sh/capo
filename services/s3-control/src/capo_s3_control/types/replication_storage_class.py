"""Generated from Smithy shape ``com.amazonaws.s3control#ReplicationStorageClass``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ReplicationStorageClass: TypeAlias = Literal[
    "STANDARD",
    "REDUCED_REDUNDANCY",
    "STANDARD_IA",
    "ONEZONE_IA",
    "INTELLIGENT_TIERING",
    "GLACIER",
    "DEEP_ARCHIVE",
    "OUTPOSTS",
    "GLACIER_IR",
]


# --- restXml ser/de ---
def _to_xml_text(value: ReplicationStorageClass) -> str:
    return value


def _from_xml_text(text: str) -> ReplicationStorageClass:
    return cast(ReplicationStorageClass, text)


def _serialize_xml(value: ReplicationStorageClass, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ReplicationStorageClass:
    return _from_xml_text(el.text or "")
