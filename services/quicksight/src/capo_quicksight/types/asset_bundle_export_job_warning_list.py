"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleExportJobWarningList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_export_job_warning

AssetBundleExportJobWarningList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_export_job_warning.AssetBundleExportJobWarning"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetBundleExportJobWarningList:
    import capo_quicksight.types.asset_bundle_export_job_warning

    out: AssetBundleExportJobWarningList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_export_job_warning._deserialize_json(
                item
            )
        )
    return out
