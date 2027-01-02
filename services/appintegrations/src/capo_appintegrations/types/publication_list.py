"""Generated from Smithy shape ``com.amazonaws.appintegrations#PublicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.publication

PublicationList: TypeAlias = list["capo_appintegrations.types.publication.Publication"]


# --- restJson1 ser/de ---
def _serialize_json(value: PublicationList) -> list:
    import capo_appintegrations.types.publication

    out: list = []
    for item in value:
        out.append(capo_appintegrations.types.publication._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PublicationList:
    import capo_appintegrations.types.publication

    out: PublicationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appintegrations.types.publication._deserialize_json(item))
    return out
