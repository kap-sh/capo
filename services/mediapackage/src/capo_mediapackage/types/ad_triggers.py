"""Generated from Smithy shape ``com.amazonaws.mediapackage#AdTriggers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage.types.__ad_triggers_element

AdTriggers: TypeAlias = list[
    "capo_mediapackage.types.__ad_triggers_element.__AdTriggersElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AdTriggers) -> list:
    import capo_mediapackage.types.__ad_triggers_element

    out: list = []
    for item in value:
        out.append(capo_mediapackage.types.__ad_triggers_element._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AdTriggers:
    import capo_mediapackage.types.__ad_triggers_element

    out: AdTriggers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackage.types.__ad_triggers_element._deserialize_json(item)
        )
    return out
