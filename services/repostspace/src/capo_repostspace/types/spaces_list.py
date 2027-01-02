"""Generated from Smithy shape ``com.amazonaws.repostspace#SpacesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.space_data

SpacesList: TypeAlias = list["capo_repostspace.types.space_data.SpaceData"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpacesList:
    import capo_repostspace.types.space_data

    out: SpacesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_repostspace.types.space_data._deserialize_json(item))
    return out


def _redact_sensitive(value: SpacesList) -> list[Any]:
    import capo_repostspace.types.space_data

    return [capo_repostspace.types.space_data._redact_sensitive(item) for item in value]
