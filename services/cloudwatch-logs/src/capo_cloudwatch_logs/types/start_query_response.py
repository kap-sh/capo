"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#StartQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.query_id


class StartQueryResponse(TypedDict, closed=True):
    query_id: NotRequired["capo_cloudwatch_logs.types.query_id.QueryId"]
    """<p>The unique ID of the query. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartQueryResponse:
    out: StartQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    return out
