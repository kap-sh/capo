"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobDataSetOverrideParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters

AssetBundleImportJobDataSetOverrideParametersList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters.AssetBundleImportJobDataSetOverrideParameters"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobDataSetOverrideParametersList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobDataSetOverrideParametersList:
    import capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters

    out: AssetBundleImportJobDataSetOverrideParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_set_override_parameters._deserialize_json(
                item
            )
        )
    return out
