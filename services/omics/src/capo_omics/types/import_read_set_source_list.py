"""Generated from Smithy shape ``com.amazonaws.omics#ImportReadSetSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.import_read_set_source_item

ImportReadSetSourceList: TypeAlias = list[
    "capo_omics.types.import_read_set_source_item.ImportReadSetSourceItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportReadSetSourceList:
    import capo_omics.types.import_read_set_source_item

    out: ImportReadSetSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.import_read_set_source_item._deserialize_json(item))
    return out
