"""Generated from Smithy shape ``com.amazonaws.s3#Initiated``."""

import datetime
from typing import TypeAlias

from capo_s3._protocol.xml import Element

Initiated: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> Initiated:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> Initiated:
    return _from_xml_text(el.text or "")
