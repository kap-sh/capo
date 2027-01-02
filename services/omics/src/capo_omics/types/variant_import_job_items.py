"""Generated from Smithy shape ``com.amazonaws.omics#VariantImportJobItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.variant_import_job_item

VariantImportJobItems: TypeAlias = list[
    "capo_omics.types.variant_import_job_item.VariantImportJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VariantImportJobItems:
    import capo_omics.types.variant_import_job_item

    out: VariantImportJobItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.variant_import_job_item._deserialize_json(item))
    return out
