"""Generated from Smithy shape ``com.amazonaws.omics#ReadSetUploadPartList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.read_set_upload_part_list_item

ReadSetUploadPartList: TypeAlias = list[
    "capo_omics.types.read_set_upload_part_list_item.ReadSetUploadPartListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReadSetUploadPartList:
    import capo_omics.types.read_set_upload_part_list_item

    out: ReadSetUploadPartList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_omics.types.read_set_upload_part_list_item._deserialize_json(item)
        )
    return out
