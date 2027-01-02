"""Generated from Smithy shape ``com.amazonaws.cloudfront#timestamp``."""

import datetime
from typing import TypeAlias

from capo_cloudfront._protocol.xml import Element

timestamp: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> timestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> timestamp:
    return _from_xml_text(el.text or "")
