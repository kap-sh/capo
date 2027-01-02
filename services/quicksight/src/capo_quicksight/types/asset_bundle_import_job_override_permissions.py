"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobOverridePermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list
    import capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list


class AssetBundleImportJobOverridePermissions(TypedDict, closed=True):
    data_sources: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list.AssetBundleImportJobDataSourceOverridePermissionsList"
    ]
    """<p>A list of permissions overrides for any <code>DataSource</code> resources that are present in the asset bundle that is imported.</p>"""
    data_sets: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list.AssetBundleImportJobDataSetOverridePermissionsList"
    ]
    """<p>A list of permissions overrides for any <code>DataSet</code> resources that are present in the asset bundle that is imported.</p>"""
    themes: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list.AssetBundleImportJobThemeOverridePermissionsList"
    ]
    """<p>A list of permissions overrides for any <code>Theme</code> resources that are present in the asset bundle that is imported.</p>"""
    analyses: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list.AssetBundleImportJobAnalysisOverridePermissionsList"
    ]
    """<p>A list of permissions overrides for any <code>Analysis</code> resources that are present in the asset bundle that is imported.</p>"""
    dashboards: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list.AssetBundleImportJobDashboardOverridePermissionsList"
    ]
    """<p>A list of permissions overrides for any <code>Dashboard</code> resources that are present in the asset bundle that is imported.</p>"""
    folders: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list.AssetBundleImportJobFolderOverridePermissionsList"
    ]
    """<p>A list of permissions for the folders that you want to apply overrides to.</p>"""
    topics_v2: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list.AssetBundleImportJobTopicV2OverridePermissionsList"
    ]
    """<p>A list of permissions for the topics that you want to apply overrides to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetBundleImportJobOverridePermissions) -> dict:
    out: dict = {}
    if "data_sources" in value:
        import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list

        out["DataSources"] = (
            capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list._serialize_json(
                value["data_sources"]
            )
        )
    if "data_sets" in value:
        import capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list

        out["DataSets"] = (
            capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list._serialize_json(
                value["data_sets"]
            )
        )
    if "themes" in value:
        import capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list

        out["Themes"] = (
            capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list._serialize_json(
                value["themes"]
            )
        )
    if "analyses" in value:
        import capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list

        out["Analyses"] = (
            capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list._serialize_json(
                value["analyses"]
            )
        )
    if "dashboards" in value:
        import capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list

        out["Dashboards"] = (
            capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list._serialize_json(
                value["dashboards"]
            )
        )
    if "folders" in value:
        import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list

        out["Folders"] = (
            capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list._serialize_json(
                value["folders"]
            )
        )
    if "topics_v2" in value:
        import capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list

        out["TopicsV2"] = (
            capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list._serialize_json(
                value["topics_v2"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AssetBundleImportJobOverridePermissions:
    out: AssetBundleImportJobOverridePermissions = {}  # type: ignore[typeddict-item]
    if data.get("DataSources") is not None:
        import capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list

        out["data_sources"] = (
            capo_quicksight.types.asset_bundle_import_job_data_source_override_permissions_list._deserialize_json(
                data["DataSources"]
            )
        )
    if data.get("DataSets") is not None:
        import capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list

        out["data_sets"] = (
            capo_quicksight.types.asset_bundle_import_job_data_set_override_permissions_list._deserialize_json(
                data["DataSets"]
            )
        )
    if data.get("Themes") is not None:
        import capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list

        out["themes"] = (
            capo_quicksight.types.asset_bundle_import_job_theme_override_permissions_list._deserialize_json(
                data["Themes"]
            )
        )
    if data.get("Analyses") is not None:
        import capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list

        out["analyses"] = (
            capo_quicksight.types.asset_bundle_import_job_analysis_override_permissions_list._deserialize_json(
                data["Analyses"]
            )
        )
    if data.get("Dashboards") is not None:
        import capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list

        out["dashboards"] = (
            capo_quicksight.types.asset_bundle_import_job_dashboard_override_permissions_list._deserialize_json(
                data["Dashboards"]
            )
        )
    if data.get("Folders") is not None:
        import capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list

        out["folders"] = (
            capo_quicksight.types.asset_bundle_import_job_folder_override_permissions_list._deserialize_json(
                data["Folders"]
            )
        )
    if data.get("TopicsV2") is not None:
        import capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list

        out["topics_v2"] = (
            capo_quicksight.types.asset_bundle_import_job_topic_v2_override_permissions_list._deserialize_json(
                data["TopicsV2"]
            )
        )
    return out
