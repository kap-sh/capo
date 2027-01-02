"""Generated from Smithy shape ``com.amazonaws.route53#QueryLoggingConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.query_logging_config

QueryLoggingConfigs: TypeAlias = list[
    "capo_route_53.types.query_logging_config.QueryLoggingConfig"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> QueryLoggingConfigs:
    import capo_route_53.types.query_logging_config

    out: QueryLoggingConfigs = []
    for child in el.findall("QueryLoggingConfig"):
        out.append(capo_route_53.types.query_logging_config._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> QueryLoggingConfigs:
    import capo_route_53.types.query_logging_config

    out: QueryLoggingConfigs = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.query_logging_config._deserialize_xml(child))
    return out
