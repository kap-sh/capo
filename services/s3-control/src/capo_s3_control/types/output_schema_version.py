"""Generated from Smithy shape ``com.amazonaws.s3control#OutputSchemaVersion``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

OutputSchemaVersion: TypeAlias = Literal["V_1",]


# --- restXml ser/de ---
def _to_xml_text(value: OutputSchemaVersion) -> str:
    return value


def _from_xml_text(text: str) -> OutputSchemaVersion:
    return cast(OutputSchemaVersion, text)


def _serialize_xml(value: OutputSchemaVersion, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OutputSchemaVersion:
    return _from_xml_text(el.text or "")
