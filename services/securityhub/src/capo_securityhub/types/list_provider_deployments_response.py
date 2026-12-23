"""Generated from Smithy shape ``com.amazonaws.securityhub#ListProviderDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.provider_deployment_summary_list


class ListProviderDeploymentsResponse(TypedDict, closed=True):
    provider_deployments: NotRequired[
        "capo_securityhub.types.provider_deployment_summary_list.ProviderDeploymentSummaryList"
    ]
    """<p>The provider deployments in your account, as <code>ProviderDeploymentSummary</code> objects.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProviderDeploymentsResponse) -> dict:
    out: dict = {}
    if "provider_deployments" in value:
        import capo_securityhub.types.provider_deployment_summary_list

        out["ProviderDeployments"] = (
            capo_securityhub.types.provider_deployment_summary_list.serialize_json(
                value["provider_deployments"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListProviderDeploymentsResponse:
    out: ListProviderDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProviderDeployments") is not None:
        import capo_securityhub.types.provider_deployment_summary_list

        out["provider_deployments"] = (
            capo_securityhub.types.provider_deployment_summary_list.deserialize_json(
                data["ProviderDeployments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
