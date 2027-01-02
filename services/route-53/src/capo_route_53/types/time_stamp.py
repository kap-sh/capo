"""Generated from Smithy shape ``com.amazonaws.route53#TimeStamp``."""

import datetime
from typing import TypeAlias

from capo_route_53._protocol.xml import Element

TimeStamp: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> TimeStamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> TimeStamp:
    return _from_xml_text(el.text or "")
