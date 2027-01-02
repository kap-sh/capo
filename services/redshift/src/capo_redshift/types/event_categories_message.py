"""Generated from Smithy shape ``com.amazonaws.redshift#EventCategoriesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.event_categories_map_list


class EventCategoriesMessage(TypedDict, closed=True):
    event_categories_map_list: NotRequired[
        "capo_redshift.types.event_categories_map_list.EventCategoriesMapList"
    ]
    """<p>A list of event categories descriptions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventCategoriesMessage:
    out: EventCategoriesMessage = {}  # type: ignore[typeddict-item]
    child_event_categories_map_list = el.find("EventCategoriesMapList")
    if child_event_categories_map_list is not None:
        import capo_redshift.types.event_categories_map_list

        out["event_categories_map_list"] = (
            capo_redshift.types.event_categories_map_list._deserialize_query(
                child_event_categories_map_list
            )
        )
    return out
