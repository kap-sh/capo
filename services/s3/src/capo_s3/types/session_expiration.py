"""Generated from Smithy shape ``com.amazonaws.s3#SessionExpiration``."""

import datetime
from typing import TypeAlias

from capo_s3._protocol.xml import Element

SessionExpiration: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def from_xml_text(text: str) -> SessionExpiration:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_xml(el: Element) -> SessionExpiration:
    return from_xml_text(el.text or "")
