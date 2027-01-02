"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobAnalysisOverrideParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters

AssetBundleImportJobAnalysisOverrideParametersList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters.AssetBundleImportJobAnalysisOverrideParameters"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobAnalysisOverrideParametersList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobAnalysisOverrideParametersList:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters

    out: AssetBundleImportJobAnalysisOverrideParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_analysis_override_parameters._deserialize_json(
                item
            )
        )
    return out
