"""Generated from Smithy shape ``com.amazonaws.s3#RenameSourceIfUnmodifiedSince``."""

import datetime
from email.utils import format_datetime as _fmt_http
from typing import TypeAlias

from capo_s3._protocol.xml import Element, SubElement

RenameSourceIfUnmodifiedSince: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _to_xml_text(value: RenameSourceIfUnmodifiedSince) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return _fmt_http(value, usegmt=True)


def _serialize_xml(
    value: RenameSourceIfUnmodifiedSince, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
