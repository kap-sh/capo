"""Generated from Smithy shape ``com.amazonaws.cloudfront#RealtimeMetricsSubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

RealtimeMetricsSubscriptionStatus: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restXml ser/de ---
def _to_xml_text(value: RealtimeMetricsSubscriptionStatus) -> str:
    return value


def _from_xml_text(text: str) -> RealtimeMetricsSubscriptionStatus:
    return cast(RealtimeMetricsSubscriptionStatus, text)


def _serialize_xml(
    value: RealtimeMetricsSubscriptionStatus, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> RealtimeMetricsSubscriptionStatus:
    return _from_xml_text(el.text or "")
