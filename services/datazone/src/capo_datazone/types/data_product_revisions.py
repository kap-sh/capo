"""Generated from Smithy shape ``com.amazonaws.datazone#DataProductRevisions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.data_product_revision

DataProductRevisions: TypeAlias = list[
    "capo_datazone.types.data_product_revision.DataProductRevision"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataProductRevisions:
    import capo_datazone.types.data_product_revision

    out: DataProductRevisions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.data_product_revision._deserialize_json(item))
    return out
