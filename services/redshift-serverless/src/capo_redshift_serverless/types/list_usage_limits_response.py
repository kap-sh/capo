"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListUsageLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.pagination_token
    import capo_redshift_serverless.types.usage_limits


class ListUsageLimitsResponse(TypedDict, closed=True):
    usage_limits: NotRequired["capo_redshift_serverless.types.usage_limits.UsageLimits"]
    """<p>An array of returned usage limit objects.</p>"""
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUsageLimitsResponse:
    out: ListUsageLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("usageLimits") is not None:
        import capo_redshift_serverless.types.usage_limits

        out["usage_limits"] = (
            capo_redshift_serverless.types.usage_limits._deserialize_aws_json_1_1(
                data["usageLimits"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
