"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ListLogGroupsForQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifiers
    import capo_cloudwatch_logs.types.next_token


class ListLogGroupsForQueryResponse(TypedDict, closed=True):
    log_group_identifiers: NotRequired[
        "capo_cloudwatch_logs.types.log_group_identifiers.LogGroupIdentifiers"
    ]
    """<p>An array of the names and ARNs of the log groups that were processed in the query.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLogGroupsForQueryResponse:
    out: ListLogGroupsForQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("logGroupIdentifiers") is not None:
        import capo_cloudwatch_logs.types.log_group_identifiers

        out["log_group_identifiers"] = (
            capo_cloudwatch_logs.types.log_group_identifiers._deserialize_aws_json_1_1(
                data["logGroupIdentifiers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
