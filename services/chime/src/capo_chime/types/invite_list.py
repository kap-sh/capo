"""Generated from Smithy shape ``com.amazonaws.chime#InviteList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.invite

InviteList: TypeAlias = list["capo_chime.types.invite.Invite"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InviteList:
    import capo_chime.types.invite

    out: InviteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.invite.deserialize_json(item))
    return out


def redact_sensitive(value: InviteList) -> list[Any]:
    import capo_chime.types.invite

    return [capo_chime.types.invite.redact_sensitive(item) for item in value]
