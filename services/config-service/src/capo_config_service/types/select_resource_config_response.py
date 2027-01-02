"""Generated from Smithy shape ``com.amazonaws.configservice#SelectResourceConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.next_token
    import capo_config_service.types.query_info
    import capo_config_service.types.results


class SelectResourceConfigResponse(TypedDict, closed=True):
    results: NotRequired["capo_config_service.types.results.Results"]
    """<p>Returns the results for the SQL query.</p>"""
    query_info: NotRequired["capo_config_service.types.query_info.QueryInfo"]
    """<p>Returns the <code>QueryInfo</code> object.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned in a previous request that you use to request the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SelectResourceConfigResponse:
    out: SelectResourceConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_config_service.types.results

        out["results"] = capo_config_service.types.results._deserialize_aws_json_1_1(
            data["Results"]
        )
    if data.get("QueryInfo") is not None:
        import capo_config_service.types.query_info

        out["query_info"] = (
            capo_config_service.types.query_info._deserialize_aws_json_1_1(
                data["QueryInfo"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
