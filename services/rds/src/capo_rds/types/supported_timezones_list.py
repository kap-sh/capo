"""Generated from Smithy shape ``com.amazonaws.rds#SupportedTimezonesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.timezone

SupportedTimezonesList: TypeAlias = list["capo_rds.types.timezone.Timezone"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SupportedTimezonesList:
    import capo_rds.types.timezone

    out: SupportedTimezonesList = []
    for child in el.findall("Timezone"):
        out.append(capo_rds.types.timezone._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SupportedTimezonesList:
    import capo_rds.types.timezone

    out: SupportedTimezonesList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.timezone._deserialize_query(child))
    return out
