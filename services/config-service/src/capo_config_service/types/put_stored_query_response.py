"""Generated from Smithy shape ``com.amazonaws.configservice#PutStoredQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.query_arn


class PutStoredQueryResponse(TypedDict, closed=True):
    query_arn: NotRequired["capo_config_service.types.query_arn.QueryArn"]
    """<p>Amazon Resource Name (ARN) of the query. For example, arn:partition:service:region:account-id:resource-type/resource-name/resource-id.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutStoredQueryResponse:
    out: PutStoredQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("QueryArn") is not None:
        out["query_arn"] = data["QueryArn"]
    return out
