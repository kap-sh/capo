"""Generated from Smithy shape ``com.amazonaws.neptune#SupportedTimezonesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.timezone

SupportedTimezonesList: TypeAlias = list["capo_neptune.types.timezone.Timezone"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> SupportedTimezonesList:
    import capo_neptune.types.timezone

    out: SupportedTimezonesList = []
    for child in el.findall("Timezone"):
        out.append(capo_neptune.types.timezone.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> SupportedTimezonesList:
    import capo_neptune.types.timezone

    out: SupportedTimezonesList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.timezone.deserialize_query(child))
    return out
