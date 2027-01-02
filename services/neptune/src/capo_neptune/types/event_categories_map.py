"""Generated from Smithy shape ``com.amazonaws.neptune#EventCategoriesMap``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.event_categories_list
    import capo_neptune.types.string


class EventCategoriesMap(TypedDict, closed=True):
    source_type: NotRequired["capo_neptune.types.string.String"]
    """<p>The source type that the returned categories belong to</p>"""
    event_categories: NotRequired[
        "capo_neptune.types.event_categories_list.EventCategoriesList"
    ]
    """<p>The event categories for the specified source type</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventCategoriesMap:
    out: EventCategoriesMap = {}  # type: ignore[typeddict-item]
    child_source_type = el.find("SourceType")
    if child_source_type is not None:
        out["source_type"] = str(child_source_type.text or "")
    child_event_categories = el.find("EventCategories")
    if child_event_categories is not None:
        import capo_neptune.types.event_categories_list

        out["event_categories"] = (
            capo_neptune.types.event_categories_list._deserialize_query(
                child_event_categories
            )
        )
    return out
