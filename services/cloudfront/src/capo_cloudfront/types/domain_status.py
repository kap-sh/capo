"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

DomainStatus: TypeAlias = Literal[
    "active",
    "inactive",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> DomainStatus:
    return cast(DomainStatus, text)


def deserialize_xml(el: Element) -> DomainStatus:
    return from_xml_text(el.text or "")
