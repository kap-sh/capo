"""Generated from Smithy shape ``com.amazonaws.s3control#Expiration``."""

import datetime
from typing import TypeAlias

from capo_s3_control._protocol.xml import Element

Expiration: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def from_xml_text(text: str) -> Expiration:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_xml(el: Element) -> Expiration:
    return from_xml_text(el.text or "")
