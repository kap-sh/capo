"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeQueryDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.query_definition_list


class DescribeQueryDefinitionsResponse(TypedDict, closed=True):
    query_definitions: NotRequired[
        "capo_cloudwatch_logs.types.query_definition_list.QueryDefinitionList"
    ]
    """<p>The list of query definitions that match your request.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeQueryDefinitionsResponse:
    out: DescribeQueryDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("queryDefinitions") is not None:
        import capo_cloudwatch_logs.types.query_definition_list

        out["query_definitions"] = (
            capo_cloudwatch_logs.types.query_definition_list._deserialize_aws_json_1_1(
                data["queryDefinitions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
