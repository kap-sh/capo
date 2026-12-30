"""Generated from Smithy shape ``com.amazonaws.route53#FeatureStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

FeatureStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "ENABLING",
    "DISABLING",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> FeatureStatus:
    return cast(FeatureStatus, text)


def deserialize_xml(el: Element) -> FeatureStatus:
    return from_xml_text(el.text or "")
