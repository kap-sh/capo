"""Generated from Smithy shape ``com.amazonaws.cloudfront#ICPRecordalStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

ICPRecordalStatus: TypeAlias = Literal[
    "APPROVED",
    "SUSPENDED",
    "PENDING",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> ICPRecordalStatus:
    return cast(ICPRecordalStatus, text)


def deserialize_xml(el: Element) -> ICPRecordalStatus:
    return from_xml_text(el.text or "")
