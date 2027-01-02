"""Generated from Smithy shape ``com.amazonaws.s3control#AsyncCreationTimestamp``."""

import datetime
from typing import TypeAlias

from capo_s3_control._protocol.xml import Element

AsyncCreationTimestamp: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> AsyncCreationTimestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> AsyncCreationTimestamp:
    return _from_xml_text(el.text or "")
