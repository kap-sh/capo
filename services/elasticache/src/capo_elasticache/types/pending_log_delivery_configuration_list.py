"""Generated from Smithy shape ``com.amazonaws.elasticache#PendingLogDeliveryConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.pending_log_delivery_configuration

PendingLogDeliveryConfigurationList: TypeAlias = list[
    "capo_elasticache.types.pending_log_delivery_configuration.PendingLogDeliveryConfiguration"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PendingLogDeliveryConfigurationList:
    import capo_elasticache.types.pending_log_delivery_configuration

    out: PendingLogDeliveryConfigurationList = []
    for child in el.findall("member"):
        out.append(
            capo_elasticache.types.pending_log_delivery_configuration.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> PendingLogDeliveryConfigurationList:
    import capo_elasticache.types.pending_log_delivery_configuration

    out: PendingLogDeliveryConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.pending_log_delivery_configuration.deserialize_query(
                child
            )
        )
    return out
