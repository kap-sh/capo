"""Generated from Smithy shape ``com.amazonaws.quicksight#ListAssetBundleImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.asset_bundle_import_job_summary_list
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListAssetBundleImportJobsResponse(TypedDict, closed=True):
    asset_bundle_import_job_summary_list: NotRequired[
        "capo_quicksight.types.asset_bundle_import_job_summary_list.AssetBundleImportJobSummaryList"
    ]
    """<p>A list of import job summaries.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetBundleImportJobsResponse:
    out: ListAssetBundleImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssetBundleImportJobSummaryList") is not None:
        import capo_quicksight.types.asset_bundle_import_job_summary_list

        out["asset_bundle_import_job_summary_list"] = (
            capo_quicksight.types.asset_bundle_import_job_summary_list._deserialize_json(
                data["AssetBundleImportJobSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
