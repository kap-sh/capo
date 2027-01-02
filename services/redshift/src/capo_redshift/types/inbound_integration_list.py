"""Generated from Smithy shape ``com.amazonaws.redshift#InboundIntegrationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.inbound_integration

InboundIntegrationList: TypeAlias = list[
    "capo_redshift.types.inbound_integration.InboundIntegration"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InboundIntegrationList:
    import capo_redshift.types.inbound_integration

    out: InboundIntegrationList = []
    for child in el.findall("InboundIntegration"):
        out.append(capo_redshift.types.inbound_integration._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> InboundIntegrationList:
    import capo_redshift.types.inbound_integration

    out: InboundIntegrationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.inbound_integration._deserialize_query(child))
    return out
