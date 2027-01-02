"""Generated from Smithy shape ``com.amazonaws.s3tables#FindingCategoryCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.finding_category

FindingCategoryCounts: TypeAlias = dict[
    "capo_s3tables.types.finding_category.FindingCategory", "int"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingCategoryCounts:
    out: FindingCategoryCounts = {}
    for key, value in data.items():
        import capo_s3tables.types.finding_category

        if value is None:
            continue
        out[capo_s3tables.types.finding_category._deserialize_json(key)] = value
    return out
