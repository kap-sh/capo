"""Generated from Smithy shape ``com.amazonaws.athena#DataCatalogSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.data_catalog_summary

DataCatalogSummaryList: TypeAlias = list[
    "capo_athena.types.data_catalog_summary.DataCatalogSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataCatalogSummaryList:
    import capo_athena.types.data_catalog_summary

    out: DataCatalogSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.data_catalog_summary._deserialize_json(item))
    return out
