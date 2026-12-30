"""Generated from Smithy shape ``com.amazonaws.docdb#EventList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.event

EventList: TypeAlias = list["capo_docdb.types.event.Event"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> EventList:
    import capo_docdb.types.event

    out: EventList = []
    for child in el.findall("Event"):
        out.append(capo_docdb.types.event.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> EventList:
    import capo_docdb.types.event

    out: EventList = []
    for child in parent.findall(tag):
        out.append(capo_docdb.types.event.deserialize_query(child))
    return out
