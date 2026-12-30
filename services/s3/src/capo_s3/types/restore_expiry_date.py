"""Generated from Smithy shape ``com.amazonaws.s3#RestoreExpiryDate``."""

import datetime
from typing import TypeAlias

from capo_s3._protocol.xml import Element

RestoreExpiryDate: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def from_xml_text(text: str) -> RestoreExpiryDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_xml(el: Element) -> RestoreExpiryDate:
    return from_xml_text(el.text or "")
