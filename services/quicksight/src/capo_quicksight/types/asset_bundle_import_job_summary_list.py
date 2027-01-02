"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_summary

AssetBundleImportJobSummaryList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_summary.AssetBundleImportJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetBundleImportJobSummaryList:
    import capo_quicksight.types.asset_bundle_import_job_summary

    out: AssetBundleImportJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_summary._deserialize_json(
                item
            )
        )
    return out
