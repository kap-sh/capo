"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleExportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.asset_bundle_export_format
    import capo_quicksight.types.asset_bundle_export_job_status
    import capo_quicksight.types.boolean
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.timestamp


class AssetBundleExportJobSummary(TypedDict, closed=True):
    job_status: NotRequired[
        "capo_quicksight.types.asset_bundle_export_job_status.AssetBundleExportJobStatus"
    ]
    """<p>The current status of the export job.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the export job.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the export job was created.</p>"""
    asset_bundle_export_job_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the export job.</p>"""
    include_all_dependencies: "capo_quicksight.types.boolean.Boolean"
    """<p>The flag that determines the inclusion of resource dependencies in the returned asset bundle.</p>"""
    export_format: NotRequired[
        "capo_quicksight.types.asset_bundle_export_format.AssetBundleExportFormat"
    ]
    """<p>The format for the export job.</p>"""
    include_permissions: "capo_quicksight.types.boolean.Boolean"
    """<p>The flag that determines the inclusion of permissions associated with each resource ARN.</p>"""
    include_tags: "capo_quicksight.types.boolean.Boolean"
    """<p>The flag that determines the inclusion of tags associated with each resource ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetBundleExportJobSummary:
    out: AssetBundleExportJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("JobStatus") is not None:
        import capo_quicksight.types.asset_bundle_export_job_status

        out["job_status"] = (
            capo_quicksight.types.asset_bundle_export_job_status._deserialize_json(
                data["JobStatus"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("AssetBundleExportJobId") is not None:
        out["asset_bundle_export_job_id"] = data["AssetBundleExportJobId"]
    if data.get("IncludeAllDependencies") is not None:
        out["include_all_dependencies"] = data["IncludeAllDependencies"]
    else:
        out["include_all_dependencies"] = False
    if data.get("ExportFormat") is not None:
        import capo_quicksight.types.asset_bundle_export_format

        out["export_format"] = (
            capo_quicksight.types.asset_bundle_export_format._deserialize_json(
                data["ExportFormat"]
            )
        )
    if data.get("IncludePermissions") is not None:
        out["include_permissions"] = data["IncludePermissions"]
    else:
        out["include_permissions"] = False
    if data.get("IncludeTags") is not None:
        out["include_tags"] = data["IncludeTags"]
    else:
        out["include_tags"] = False
    return out
