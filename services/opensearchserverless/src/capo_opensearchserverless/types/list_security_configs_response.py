"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListSecurityConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_config_summaries


class ListSecurityConfigsResponse(TypedDict, closed=True):
    security_config_summaries: NotRequired[
        "capo_opensearchserverless.types.security_config_summaries.SecurityConfigSummaries"
    ]
    """<p>Details about the security configurations in your account.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListSecurityConfigsResponse:
    out: ListSecurityConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityConfigSummaries") is not None:
        import capo_opensearchserverless.types.security_config_summaries

        out["security_config_summaries"] = (
            capo_opensearchserverless.types.security_config_summaries._deserialize_aws_json_1_0(
                data["securityConfigSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
