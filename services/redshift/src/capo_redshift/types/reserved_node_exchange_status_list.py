"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeExchangeStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node_exchange_status

ReservedNodeExchangeStatusList: TypeAlias = list[
    "capo_redshift.types.reserved_node_exchange_status.ReservedNodeExchangeStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedNodeExchangeStatusList:
    import capo_redshift.types.reserved_node_exchange_status

    out: ReservedNodeExchangeStatusList = []
    for child in el.findall("ReservedNodeExchangeStatus"):
        out.append(
            capo_redshift.types.reserved_node_exchange_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ReservedNodeExchangeStatusList:
    import capo_redshift.types.reserved_node_exchange_status

    out: ReservedNodeExchangeStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.reserved_node_exchange_status._deserialize_query(child)
        )
    return out
