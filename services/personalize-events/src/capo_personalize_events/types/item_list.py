"""Generated from Smithy shape ``com.amazonaws.personalizeevents#ItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_events.types.item

ItemList: TypeAlias = list["capo_personalize_events.types.item.Item"]


# --- restJson1 ser/de ---
def _serialize_json(value: ItemList) -> list:
    import capo_personalize_events.types.item

    out: list = []
    for item in value:
        out.append(capo_personalize_events.types.item._serialize_json(item))
    return out


def _redact_sensitive(value: ItemList) -> list[Any]:
    import capo_personalize_events.types.item

    return [
        capo_personalize_events.types.item._redact_sensitive(item) for item in value
    ]
