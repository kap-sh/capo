"""Generated from Smithy shape ``com.amazonaws.route53#Statistic``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

Statistic: TypeAlias = Literal[
    "Average",
    "Sum",
    "SampleCount",
    "Maximum",
    "Minimum",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> Statistic:
    return cast(Statistic, text)


def deserialize_xml(el: Element) -> Statistic:
    return from_xml_text(el.text or "")
