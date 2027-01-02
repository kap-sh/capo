"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#AdvancedEventSelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.advanced_event_selector

AdvancedEventSelectors: TypeAlias = list[
    "capo_observabilityadmin.types.advanced_event_selector.AdvancedEventSelector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AdvancedEventSelectors) -> list:
    import capo_observabilityadmin.types.advanced_event_selector

    out: list = []
    for item in value:
        out.append(
            capo_observabilityadmin.types.advanced_event_selector._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AdvancedEventSelectors:
    import capo_observabilityadmin.types.advanced_event_selector

    out: AdvancedEventSelectors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.advanced_event_selector._deserialize_json(
                item
            )
        )
    return out
