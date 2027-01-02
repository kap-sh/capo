"""Generated from Smithy shape ``com.amazonaws.quicksight#StartAssetBundleImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code


class StartAssetBundleImportJobResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the import job.</p>"""
    asset_bundle_import_job_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the job. This ID is unique while the job is running. After the job is completed, you can reuse this ID for another job.</p>"""
    request_id: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Web Services response ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartAssetBundleImportJobResponse:
    out: StartAssetBundleImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AssetBundleImportJobId") is not None:
        out["asset_bundle_import_job_id"] = data["AssetBundleImportJobId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
