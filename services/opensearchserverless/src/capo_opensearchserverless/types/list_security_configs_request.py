"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListSecurityConfigsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_config_type


class ListSecurityConfigsRequest(TypedDict, closed=True):
    type: "capo_opensearchserverless.types.security_config_type.SecurityConfigType"
    """<p>The type of security configuration.</p>"""
    next_token: NotRequired["str"]
    """<p>If your initial <code>ListSecurityConfigs</code> operation returns a <code>nextToken</code>, you can include the returned <code>nextToken</code> in subsequent <code>ListSecurityConfigs</code> operations, which returns results in the next page.</p>"""
    max_results: NotRequired["int"]
    """<p>An optional parameter that specifies the maximum number of results to return. You can use <code>nextToken</code> to get the next page of results. The default is 20.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListSecurityConfigsRequest) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
