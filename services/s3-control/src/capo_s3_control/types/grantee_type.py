"""Generated from Smithy shape ``com.amazonaws.s3control#GranteeType``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

GranteeType: TypeAlias = Literal[
    "DIRECTORY_USER",
    "DIRECTORY_GROUP",
    "IAM",
    "ATTRIBUTE",
]


# --- restXml ser/de ---
def _to_xml_text(value: GranteeType) -> str:
    return value


def _from_xml_text(text: str) -> GranteeType:
    return cast(GranteeType, text)


def _serialize_xml(value: GranteeType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> GranteeType:
    return _from_xml_text(el.text or "")
