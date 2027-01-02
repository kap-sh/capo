"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListEventTypesFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_notifications.types.list_event_types_filter

ListEventTypesFilters: TypeAlias = list[
    "capo_codestar_notifications.types.list_event_types_filter.ListEventTypesFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListEventTypesFilters) -> list:
    import capo_codestar_notifications.types.list_event_types_filter

    out: list = []
    for item in value:
        out.append(
            capo_codestar_notifications.types.list_event_types_filter._serialize_json(
                item
            )
        )
    return out
