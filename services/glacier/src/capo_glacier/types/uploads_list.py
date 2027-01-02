"""Generated from Smithy shape ``com.amazonaws.glacier#UploadsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.upload_list_element

UploadsList: TypeAlias = list[
    "capo_glacier.types.upload_list_element.UploadListElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UploadsList:
    import capo_glacier.types.upload_list_element

    out: UploadsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glacier.types.upload_list_element._deserialize_json(item))
    return out
