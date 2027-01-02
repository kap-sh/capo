"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobThemeOverrideParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_theme_override_parameters

AssetBundleImportJobThemeOverrideParametersList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_theme_override_parameters.AssetBundleImportJobThemeOverrideParameters"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobThemeOverrideParametersList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_theme_override_parameters

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_theme_override_parameters._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobThemeOverrideParametersList:
    import capo_quicksight.types.asset_bundle_import_job_theme_override_parameters

    out: AssetBundleImportJobThemeOverrideParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_theme_override_parameters._deserialize_json(
                item
            )
        )
    return out
