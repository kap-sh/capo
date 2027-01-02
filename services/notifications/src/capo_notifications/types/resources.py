"""Generated from Smithy shape ``com.amazonaws.notifications#Resources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.resource

Resources: TypeAlias = list["capo_notifications.types.resource.Resource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Resources:
    import capo_notifications.types.resource

    out: Resources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.resource._deserialize_json(item))
    return out
