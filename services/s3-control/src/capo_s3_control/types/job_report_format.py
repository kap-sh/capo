"""Generated from Smithy shape ``com.amazonaws.s3control#JobReportFormat``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

JobReportFormat: TypeAlias = Literal["Report_CSV_20180820",]


# --- restXml ser/de ---
def _to_xml_text(value: JobReportFormat) -> str:
    return value


def _from_xml_text(text: str) -> JobReportFormat:
    return cast(JobReportFormat, text)


def _serialize_xml(value: JobReportFormat, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> JobReportFormat:
    return _from_xml_text(el.text or "")
