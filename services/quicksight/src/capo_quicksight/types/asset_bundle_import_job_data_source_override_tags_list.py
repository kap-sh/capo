"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobDataSourceOverrideTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_tags

AssetBundleImportJobDataSourceOverrideTagsList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_data_source_override_tags.AssetBundleImportJobDataSourceOverrideTags"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobDataSourceOverrideTagsList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_tags

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_source_override_tags._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobDataSourceOverrideTagsList:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_tags

    out: AssetBundleImportJobDataSourceOverrideTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_source_override_tags._deserialize_json(
                item
            )
        )
    return out
