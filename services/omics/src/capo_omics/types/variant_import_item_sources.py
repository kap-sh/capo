"""Generated from Smithy shape ``com.amazonaws.omics#VariantImportItemSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.variant_import_item_source

VariantImportItemSources: TypeAlias = list[
    "capo_omics.types.variant_import_item_source.VariantImportItemSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VariantImportItemSources) -> list:
    import capo_omics.types.variant_import_item_source

    out: list = []
    for item in value:
        out.append(capo_omics.types.variant_import_item_source._serialize_json(item))
    return out
