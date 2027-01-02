"""Generated from Smithy shape ``com.amazonaws.location#ForecastedEventsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.forecasted_event

ForecastedEventsList: TypeAlias = list[
    "capo_location.types.forecasted_event.ForecastedEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ForecastedEventsList:
    import capo_location.types.forecasted_event

    out: ForecastedEventsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.forecasted_event._deserialize_json(item))
    return out


def _redact_sensitive(value: ForecastedEventsList) -> list[Any]:
    import capo_location.types.forecasted_event

    return [
        capo_location.types.forecasted_event._redact_sensitive(item) for item in value
    ]
