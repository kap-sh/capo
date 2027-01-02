"""Generated from Smithy shape ``com.amazonaws.s3control#JobTerminationDate``."""

import datetime
from typing import TypeAlias

from capo_s3_control._protocol.xml import Element

JobTerminationDate: TypeAlias = datetime.datetime


# --- restXml ser/de ---
def _from_xml_text(text: str) -> JobTerminationDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_xml(el: Element) -> JobTerminationDate:
    return _from_xml_text(el.text or "")
