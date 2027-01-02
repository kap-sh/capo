"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#UserList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.user

UserList: TypeAlias = list["capo_directory_service_data.types.user.User"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserList:
    import capo_directory_service_data.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service_data.types.user._deserialize_json(item))
    return out


def _redact_sensitive(value: UserList) -> list[Any]:
    import capo_directory_service_data.types.user

    return [
        capo_directory_service_data.types.user._redact_sensitive(item) for item in value
    ]
