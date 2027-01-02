"""Generated from Smithy shape ``com.amazonaws.docdb#EventCategoriesMapList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.event_categories_map

EventCategoriesMapList: TypeAlias = list[
    "capo_docdb.types.event_categories_map.EventCategoriesMap"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventCategoriesMapList:
    import capo_docdb.types.event_categories_map

    out: EventCategoriesMapList = []
    for child in el.findall("EventCategoriesMap"):
        out.append(capo_docdb.types.event_categories_map._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EventCategoriesMapList:
    import capo_docdb.types.event_categories_map

    out: EventCategoriesMapList = []
    for child in parent.findall(tag):
        out.append(capo_docdb.types.event_categories_map._deserialize_query(child))
    return out
