"""Generated from Smithy shape ``com.amazonaws.s3#TransitionStorageClass``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

TransitionStorageClass: TypeAlias = Literal[
    "GLACIER",
    "STANDARD_IA",
    "ONEZONE_IA",
    "INTELLIGENT_TIERING",
    "DEEP_ARCHIVE",
    "GLACIER_IR",
]


# --- restXml ser/de ---
def _to_xml_text(value: TransitionStorageClass) -> str:
    return value


def _from_xml_text(text: str) -> TransitionStorageClass:
    return cast(TransitionStorageClass, text)


def _serialize_xml(value: TransitionStorageClass, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> TransitionStorageClass:
    return _from_xml_text(el.text or "")
