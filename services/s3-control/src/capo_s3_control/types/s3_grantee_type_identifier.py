"""Generated from Smithy shape ``com.amazonaws.s3control#S3GranteeTypeIdentifier``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

S3GranteeTypeIdentifier: TypeAlias = Literal[
    "id",
    "emailAddress",
    "uri",
]


# --- restXml ser/de ---
def _to_xml_text(value: S3GranteeTypeIdentifier) -> str:
    return value


def _from_xml_text(text: str) -> S3GranteeTypeIdentifier:
    return cast(S3GranteeTypeIdentifier, text)


def _serialize_xml(value: S3GranteeTypeIdentifier, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> S3GranteeTypeIdentifier:
    return _from_xml_text(el.text or "")
