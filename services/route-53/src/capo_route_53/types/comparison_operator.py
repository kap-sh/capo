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
def _from_xml_text(text: str) -> ComparisonOperator:
    return cast(ComparisonOperator, text)


def _deserialize_xml(el: Element) -> ComparisonOperator:
    return _from_xml_text(el.text or "")
