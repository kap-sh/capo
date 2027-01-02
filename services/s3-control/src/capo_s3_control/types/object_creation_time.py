"""Generated from Smithy shape ``com.amazonaws.s3control#ObjectCreationTime``."""

import datetime
from typing import TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

ObjectCreationTime: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _to_xml_text(value: ObjectCreationTime) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _from_xml_text(text: str) -> ObjectCreationTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _serialize_xml(value: ObjectCreationTime, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectCreationTime:
    return _from_xml_text(el.text or "")
