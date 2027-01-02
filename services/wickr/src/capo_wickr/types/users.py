"""Generated from Smithy shape ``com.amazonaws.wickr#Users``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.user

Users: TypeAlias = list["capo_wickr.types.user.User"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Users:
    import capo_wickr.types.user

    out: Users = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.user._deserialize_json(item))
    return out


def _redact_sensitive(value: Users) -> list[Any]:
    import capo_wickr.types.user

    return [capo_wickr.types.user._redact_sensitive(item) for item in value]
