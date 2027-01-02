"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobAnalysisOverrideTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_tags

AssetBundleImportJobAnalysisOverrideTagsList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_analysis_override_tags.AssetBundleImportJobAnalysisOverrideTags"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobAnalysisOverrideTagsList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_tags

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_analysis_override_tags._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobAnalysisOverrideTagsList:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_tags

    out: AssetBundleImportJobAnalysisOverrideTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_analysis_override_tags._deserialize_json(
                item
            )
        )
    return out
