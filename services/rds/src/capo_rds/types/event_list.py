"""Generated from Smithy shape ``com.amazonaws.rds#EventList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.event

EventList: TypeAlias = list["capo_rds.types.event.Event"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventList:
    import capo_rds.types.event

    out: EventList = []
    for child in el.findall("Event"):
        out.append(capo_rds.types.event._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EventList:
    import capo_rds.types.event

    out: EventList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.event._deserialize_query(child))
    return out
