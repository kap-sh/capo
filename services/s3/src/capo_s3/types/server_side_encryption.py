"""Generated from Smithy shape ``com.amazonaws.s3#ServerSideEncryption``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

ServerSideEncryption: TypeAlias = Literal[
    "AES256",
    "aws:fsx",
    "aws:backup",
    "aws:kms",
    "aws:kms:dsse",
]


# --- restXml ser/de ---
def _to_xml_text(value: ServerSideEncryption) -> str:
    return value


def _from_xml_text(text: str) -> ServerSideEncryption:
    return cast(ServerSideEncryption, text)


def _serialize_xml(value: ServerSideEncryption, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ServerSideEncryption:
    return _from_xml_text(el.text or "")
