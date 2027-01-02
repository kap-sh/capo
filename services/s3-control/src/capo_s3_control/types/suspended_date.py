"""Generated from Smithy shape ``com.amazonaws.s3control#SuspendedDate``."""

import datetime
from typing import TypeAlias

from capo_s3_control._protocol.xml import Element

SuspendedDate: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> SuspendedDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> SuspendedDate:
    return _from_xml_text(el.text or "")
