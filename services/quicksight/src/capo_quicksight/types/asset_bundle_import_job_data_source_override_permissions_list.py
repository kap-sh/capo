"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobDataSourceOverridePermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions

AssetBundleImportJobDataSourceOverridePermissionsList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions.AssetBundleImportJobDataSourceOverridePermissions"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AssetBundleImportJobDataSourceOverridePermissionsList,
) -> list:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> AssetBundleImportJobDataSourceOverridePermissionsList:
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions

    out: AssetBundleImportJobDataSourceOverridePermissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions._deserialize_json(
                item
            )
        )
    return out
