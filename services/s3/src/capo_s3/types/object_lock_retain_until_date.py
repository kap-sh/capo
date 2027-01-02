"""Generated from Smithy shape ``com.amazonaws.s3#ObjectLockRetainUntilDate``."""

import datetime
from typing import TypeAlias

from capo_s3._protocol.xml import Element, SubElement

ObjectLockRetainUntilDate: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLockRetainUntilDate) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _from_xml_text(text: str) -> ObjectLockRetainUntilDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _serialize_xml(value: ObjectLockRetainUntilDate, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLockRetainUntilDate:
    return _from_xml_text(el.text or "")
