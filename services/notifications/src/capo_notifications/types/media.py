"""Generated from Smithy shape ``com.amazonaws.notifications#Media``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.media_element

Media: TypeAlias = list["capo_notifications.types.media_element.MediaElement"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Media:
    import capo_notifications.types.media_element

    out: Media = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.media_element._deserialize_json(item))
    return out
