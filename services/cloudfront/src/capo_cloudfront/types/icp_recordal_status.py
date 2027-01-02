"""Generated from Smithy shape ``com.amazonaws.cloudfront#ICPRecordalStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

ICPRecordalStatus: TypeAlias = Literal[
    "APPROVED",
    "SUSPENDED",
    "PENDING",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ICPRecordalStatus:
    return cast(ICPRecordalStatus, text)


def _deserialize_xml(el: Element) -> ICPRecordalStatus:
    return _from_xml_text(el.text or "")
