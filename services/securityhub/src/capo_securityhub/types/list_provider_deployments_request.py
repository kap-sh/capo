"""Generated from Smithy shape ``com.amazonaws.securityhub#ListProviderDeploymentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token


class ListProviderDeploymentsRequest(TypedDict, closed=True):
    tenant_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>Filters the results to deployments for the specified provider tenant.</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. Valid range is 1–100. The default value is 25.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token required for pagination. On your first call, set the value of this parameter to <code>NULL</code>. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. If you don't specify this parameter, the operation returns the first page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProviderDeploymentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProviderDeploymentsRequest:
    out: ListProviderDeploymentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
