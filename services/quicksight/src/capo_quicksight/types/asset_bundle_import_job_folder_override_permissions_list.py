"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobFolderOverridePermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions

AssetBundleImportJobFolderOverridePermissionsList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_folder_override_permissions.AssetBundleImportJobFolderOverridePermissions"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobFolderOverridePermissionsList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_folder_override_permissions._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobFolderOverridePermissionsList:
    import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions

    out: AssetBundleImportJobFolderOverridePermissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_folder_override_permissions._deserialize_json(
                item
            )
        )
    return out
