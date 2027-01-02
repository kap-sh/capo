"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleImportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.asset_bundle_import_failure_action
    import capo_quicksight.types.asset_bundle_import_job_status
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.timestamp


class AssetBundleImportJobSummary(TypedDict, closed=True):
    job_status: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_status.AssetBundleImportJobStatus"
    ]
    """<p>The current status of the import job.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the import job.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the import job was created.</p>"""
    asset_bundle_import_job_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job.</p>"""
    failure_action: NotRequired[
        "capo_quicksight.types.asset_bundle_import_failure_action.AssetBundleImportFailureAction"
    ]
    """<p>The failure action for the import job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetBundleImportJobSummary:
    out: AssetBundleImportJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("JobStatus") is not None:
        import capo_quicksight.types.asset_bundle_import_job_status

        out["job_status"] = (
            capo_quicksight.types.asset_bundle_import_job_status._deserialize_json(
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
    if data.get("AssetBundleImportJobId") is not None:
        out["asset_bundle_import_job_id"] = data["AssetBundleImportJobId"]
    if data.get("FailureAction") is not None:
        import capo_quicksight.types.asset_bundle_import_failure_action

        out["failure_action"] = (
            capo_quicksight.types.asset_bundle_import_failure_action._deserialize_json(
                data["FailureAction"]
            )
        )
    return out
