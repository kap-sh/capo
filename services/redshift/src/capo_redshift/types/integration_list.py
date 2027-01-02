"""Generated from Smithy shape ``com.amazonaws.redshift#IntegrationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.integration

IntegrationList: TypeAlias = list["capo_redshift.types.integration.Integration"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> IntegrationList:
    import capo_redshift.types.integration

    out: IntegrationList = []
    for child in el.findall("Integration"):
        out.append(capo_redshift.types.integration._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> IntegrationList:
    import capo_redshift.types.integration

    out: IntegrationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.integration._deserialize_query(child))
    return out
