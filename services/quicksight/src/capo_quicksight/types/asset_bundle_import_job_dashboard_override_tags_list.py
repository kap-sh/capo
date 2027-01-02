"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobDashboardOverrideTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags

AssetBundleImportJobDashboardOverrideTagsList: TypeAlias = list[
    "capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags.AssetBundleImportJobDashboardOverrideTags"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobDashboardOverrideTagsList) -> list:
    import capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AssetBundleImportJobDashboardOverrideTagsList:
    import capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags

    out: AssetBundleImportJobDashboardOverrideTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.asset_bundle_import_job_dashboard_override_tags._deserialize_json(
                item
            )
        )
    return out
