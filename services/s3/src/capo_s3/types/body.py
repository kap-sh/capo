"""Generated from Smithy shape ``com.amazonaws.s3#Body``."""

import base64
from typing import TypeAlias

from capo_s3._protocol.xml import Element

Body: TypeAlias = bytes


# --- restXml ser/de ---
def _from_xml_text(text: str) -> Body:
    return base64.b64decode(text)


def _deserialize_xml(el: Element) -> Body:
    return _from_xml_text(el.text or "")
