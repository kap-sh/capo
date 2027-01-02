"""Generated from Smithy shape ``com.amazonaws.s3#MetricsConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.metrics_configuration

MetricsConfigurationList: TypeAlias = list[
    "capo_s3.types.metrics_configuration.MetricsConfiguration"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> MetricsConfigurationList:
    import capo_s3.types.metrics_configuration

    out: MetricsConfigurationList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.metrics_configuration._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> MetricsConfigurationList:
    import capo_s3.types.metrics_configuration

    out: MetricsConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.metrics_configuration._deserialize_xml(child))
    return out
