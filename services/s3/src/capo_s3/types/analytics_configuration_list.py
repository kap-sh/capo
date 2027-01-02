"""Generated from Smithy shape ``com.amazonaws.s3#AnalyticsConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.analytics_configuration

AnalyticsConfigurationList: TypeAlias = list[
    "capo_s3.types.analytics_configuration.AnalyticsConfiguration"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AnalyticsConfigurationList:
    import capo_s3.types.analytics_configuration

    out: AnalyticsConfigurationList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.analytics_configuration._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AnalyticsConfigurationList:
    import capo_s3.types.analytics_configuration

    out: AnalyticsConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.analytics_configuration._deserialize_xml(child))
    return out
