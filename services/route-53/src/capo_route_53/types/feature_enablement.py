"""Generated from Smithy shape ``com.amazonaws.route53#FeatureEnablement``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

FeatureEnablement: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> FeatureEnablement:
    return cast(FeatureEnablement, text)


def _deserialize_xml(el: Element) -> FeatureEnablement:
    return _from_xml_text(el.text or "")
