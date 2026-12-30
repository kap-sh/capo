"""Generated from Smithy shape ``com.amazonaws.route53#ComparisonOperator``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

ComparisonOperator: TypeAlias = Literal[
    "GreaterThanOrEqualToThreshold",
    "GreaterThanThreshold",
    "LessThanThreshold",
    "LessThanOrEqualToThreshold",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> ComparisonOperator:
    return cast(ComparisonOperator, text)


def deserialize_xml(el: Element) -> ComparisonOperator:
    return from_xml_text(el.text or "")
