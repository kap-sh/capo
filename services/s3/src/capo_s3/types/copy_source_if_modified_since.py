"""Generated from Smithy shape ``com.amazonaws.s3#CopySourceIfModifiedSince``."""

import datetime
from typing import TypeAlias

from capo_s3._protocol.xml import Element, SubElement

CopySourceIfModifiedSince: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _to_xml_text(value: CopySourceIfModifiedSince) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _serialize_xml(value: CopySourceIfModifiedSince, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
