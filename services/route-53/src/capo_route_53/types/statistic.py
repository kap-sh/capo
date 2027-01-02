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
def _from_xml_text(text: str) -> Statistic:
    return cast(Statistic, text)


def _deserialize_xml(el: Element) -> Statistic:
    return _from_xml_text(el.text or "")
