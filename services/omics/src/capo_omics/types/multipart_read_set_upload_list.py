"""Generated from Smithy shape ``com.amazonaws.omics#MultipartReadSetUploadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.multipart_read_set_upload_list_item

MultipartReadSetUploadList: TypeAlias = list[
    "capo_omics.types.multipart_read_set_upload_list_item.MultipartReadSetUploadListItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> MultipartReadSetUploadList:
    import capo_omics.types.multipart_read_set_upload_list_item

    out: MultipartReadSetUploadList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_omics.types.multipart_read_set_upload_list_item.deserialize_json(item)
        )
    return out
