"""Generated from Smithy shape ``com.amazonaws.elasticache#LogDeliveryConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.log_delivery_configuration

LogDeliveryConfigurationList: TypeAlias = list[
    "capo_elasticache.types.log_delivery_configuration.LogDeliveryConfiguration"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LogDeliveryConfigurationList:
    import capo_elasticache.types.log_delivery_configuration

    out: LogDeliveryConfigurationList = []
    for child in el.findall("LogDeliveryConfiguration"):
        out.append(
            capo_elasticache.types.log_delivery_configuration._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LogDeliveryConfigurationList:
    import capo_elasticache.types.log_delivery_configuration

    out: LogDeliveryConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.log_delivery_configuration._deserialize_query(child)
        )
    return out
