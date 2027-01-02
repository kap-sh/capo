"""Generated from Smithy shape ``com.amazonaws.location#ListRouteCalculatorsResponseEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.list_route_calculators_response_entry

ListRouteCalculatorsResponseEntryList: TypeAlias = list[
    "capo_location.types.list_route_calculators_response_entry.ListRouteCalculatorsResponseEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListRouteCalculatorsResponseEntryList:
    import capo_location.types.list_route_calculators_response_entry

    out: ListRouteCalculatorsResponseEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_location.types.list_route_calculators_response_entry._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ListRouteCalculatorsResponseEntryList) -> list[Any]:
    import capo_location.types.list_route_calculators_response_entry

    return [
        capo_location.types.list_route_calculators_response_entry._redact_sensitive(
            item
        )
        for item in value
    ]
