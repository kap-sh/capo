"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutQueryDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.query_id


class PutQueryDefinitionResponse(TypedDict, closed=True):
    query_definition_id: NotRequired["capo_cloudwatch_logs.types.query_id.QueryId"]
    """<p>The ID of the query definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutQueryDefinitionResponse:
    out: PutQueryDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("queryDefinitionId") is not None:
        out["query_definition_id"] = data["queryDefinitionId"]
    return out
