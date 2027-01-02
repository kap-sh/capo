"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAssetBundleImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class DescribeAssetBundleImportJobRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account the import job was executed in. </p>"""
    asset_bundle_import_job_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the job. The job ID is set when you start a new job with a <code>StartAssetBundleImportJob</code> API call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAssetBundleImportJobRequest) -> dict:
    out: dict = {}
    return out
