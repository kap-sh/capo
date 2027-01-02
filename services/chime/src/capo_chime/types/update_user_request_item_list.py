"""Generated from Smithy shape ``com.amazonaws.chime#UpdateUserRequestItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.update_user_request_item

UpdateUserRequestItemList: TypeAlias = list[
    "capo_chime.types.update_user_request_item.UpdateUserRequestItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateUserRequestItemList) -> list:
    import capo_chime.types.update_user_request_item

    out: list = []
    for item in value:
        out.append(capo_chime.types.update_user_request_item._serialize_json(item))
    return out


def _redact_sensitive(value: UpdateUserRequestItemList) -> list[Any]:
    import capo_chime.types.update_user_request_item

    return [
        capo_chime.types.update_user_request_item._redact_sensitive(item)
        for item in value
    ]
