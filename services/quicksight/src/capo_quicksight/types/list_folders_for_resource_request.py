"""Generated from Smithy shape ``com.amazonaws.quicksight#ListFoldersForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.max_results
    import capo_quicksight.types.string


class ListFoldersForResourceRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that contains the resource.</p>"""
    resource_arn: "capo_quicksight.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) the resource whose folders you need to list.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    max_results: NotRequired["capo_quicksight.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned per request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListFoldersForResourceRequest) -> dict:
    out: dict = {}
    return out
