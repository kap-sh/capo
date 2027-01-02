"""Generated from Smithy shape ``com.amazonaws.outposts#SupportedStorageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.supported_storage_enum

SupportedStorageList: TypeAlias = list[
    "capo_outposts.types.supported_storage_enum.SupportedStorageEnum"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SupportedStorageList) -> list:
    import capo_outposts.types.supported_storage_enum

    out: list = []
    for item in value:
        out.append(capo_outposts.types.supported_storage_enum._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SupportedStorageList:
    import capo_outposts.types.supported_storage_enum

    out: SupportedStorageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.supported_storage_enum._deserialize_json(item))
    return out
