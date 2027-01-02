"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_error

AssetBundleImportJobErrorList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_error.AssetBundleImportJobError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetBundleImportJobErrorList:
    import capo_quicksight.types.asset_bundle_import_job_error

    out: AssetBundleImportJobErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_error._deserialize_json(item)
        )
    return out
