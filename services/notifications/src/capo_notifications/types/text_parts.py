"""Generated from Smithy shape ``com.amazonaws.notifications#TextParts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.text_part_id
    import capo_notifications.types.text_part_value

TextParts: TypeAlias = dict[
    "capo_notifications.types.text_part_id.TextPartId",
    "capo_notifications.types.text_part_value.TextPartValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextParts:
    out: TextParts = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_notifications.types.text_part_value

        out[key] = capo_notifications.types.text_part_value._deserialize_json(value)
    return out
