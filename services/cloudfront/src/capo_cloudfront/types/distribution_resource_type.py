"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element

DistributionResourceType: TypeAlias = Literal[
    "distribution",
    "distribution-tenant",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> DistributionResourceType:
    return cast(DistributionResourceType, text)


def _deserialize_xml(el: Element) -> DistributionResourceType:
    return _from_xml_text(el.text or "")
