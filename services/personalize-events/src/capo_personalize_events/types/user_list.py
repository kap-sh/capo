"""Generated from Smithy shape ``com.amazonaws.personalizeevents#UserList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_events.types.user

UserList: TypeAlias = list["capo_personalize_events.types.user.User"]


# --- restJson1 ser/de ---
def _serialize_json(value: UserList) -> list:
    import capo_personalize_events.types.user

    out: list = []
    for item in value:
        out.append(capo_personalize_events.types.user._serialize_json(item))
    return out


def _redact_sensitive(value: UserList) -> list[Any]:
    import capo_personalize_events.types.user

    return [
        capo_personalize_events.types.user._redact_sensitive(item) for item in value
    ]
