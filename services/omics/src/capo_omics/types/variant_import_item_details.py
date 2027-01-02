"""Generated from Smithy shape ``com.amazonaws.omics#VariantImportItemDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.variant_import_item_detail

VariantImportItemDetails: TypeAlias = list[
    "capo_omics.types.variant_import_item_detail.VariantImportItemDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VariantImportItemDetails:
    import capo_omics.types.variant_import_item_detail

    out: VariantImportItemDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.variant_import_item_detail._deserialize_json(item))
    return out
