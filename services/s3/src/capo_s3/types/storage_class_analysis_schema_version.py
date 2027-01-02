"""Generated from Smithy shape ``com.amazonaws.s3#StorageClassAnalysisSchemaVersion``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element, SubElement

StorageClassAnalysisSchemaVersion: TypeAlias = Literal["V_1",]


# --- restXml ser/de ---
def _to_xml_text(value: StorageClassAnalysisSchemaVersion) -> str:
    return value


def _from_xml_text(text: str) -> StorageClassAnalysisSchemaVersion:
    return cast(StorageClassAnalysisSchemaVersion, text)


def _serialize_xml(
    value: StorageClassAnalysisSchemaVersion, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> StorageClassAnalysisSchemaVersion:
    return _from_xml_text(el.text or "")
