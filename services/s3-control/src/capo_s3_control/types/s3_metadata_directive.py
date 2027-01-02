"""Generated from Smithy shape ``com.amazonaws.s3control#S3MetadataDirective``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

S3MetadataDirective: TypeAlias = Literal[
    "COPY",
    "REPLACE",
]


# --- restXml ser/de ---
def _to_xml_text(value: S3MetadataDirective) -> str:
    return value


def _from_xml_text(text: str) -> S3MetadataDirective:
    return cast(S3MetadataDirective, text)


def _serialize_xml(value: S3MetadataDirective, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> S3MetadataDirective:
    return _from_xml_text(el.text or "")
