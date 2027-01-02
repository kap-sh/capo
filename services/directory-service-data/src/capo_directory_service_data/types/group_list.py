"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#GroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.group

GroupList: TypeAlias = list["capo_directory_service_data.types.group.Group"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupList:
    import capo_directory_service_data.types.group

    out: GroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_directory_service_data.types.group._deserialize_json(item))
    return out


def _redact_sensitive(value: GroupList) -> list[Any]:
    import capo_directory_service_data.types.group

    return [
        capo_directory_service_data.types.group._redact_sensitive(item)
        for item in value
    ]
