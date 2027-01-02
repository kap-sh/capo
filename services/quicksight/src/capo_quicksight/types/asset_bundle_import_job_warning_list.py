"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobWarningList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_warning

AssetBundleImportJobWarningList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_warning.AssetBundleImportJobWarning"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetBundleImportJobWarningList:
    import capo_quicksight.types.asset_bundle_import_job_warning

    out: AssetBundleImportJobWarningList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_warning._deserialize_json(
                item
            )
        )
    return out
