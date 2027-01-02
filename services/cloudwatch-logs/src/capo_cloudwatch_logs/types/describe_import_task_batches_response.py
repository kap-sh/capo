"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeImportTaskBatchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.import_batch_list
    import capo_cloudwatch_logs.types.import_id
    import capo_cloudwatch_logs.types.next_token


class DescribeImportTaskBatchesResponse(TypedDict, closed=True):
    import_source_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the source being imported from.</p>"""
    import_id: NotRequired["capo_cloudwatch_logs.types.import_id.ImportId"]
    """<p>The ID of the import task.</p>"""
    import_batches: NotRequired[
        "capo_cloudwatch_logs.types.import_batch_list.ImportBatchList"
    ]
    """<p>The list of import batches that match the request filters.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of results. Not present if there are no additional results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImportTaskBatchesResponse:
    out: DescribeImportTaskBatchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("importSourceArn") is not None:
        out["import_source_arn"] = data["importSourceArn"]
    if data.get("importId") is not None:
        out["import_id"] = data["importId"]
    if data.get("importBatches") is not None:
        import capo_cloudwatch_logs.types.import_batch_list

        out["import_batches"] = (
            capo_cloudwatch_logs.types.import_batch_list._deserialize_aws_json_1_1(
                data["importBatches"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
