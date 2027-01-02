"""Generated from Smithy shape ``com.amazonaws.s3control#Format``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

Format: TypeAlias = Literal[
    "CSV",
    "Parquet",
]


# --- restXml ser/de ---
def _to_xml_text(value: Format) -> str:
    return value


def _from_xml_text(text: str) -> Format:
    return cast(Format, text)


def _serialize_xml(value: Format, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> Format:
    return _from_xml_text(el.text or "")
