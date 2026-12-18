"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListIntegrationConnectionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.integration_arn
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token


class ListIntegrationConnectionsRequest(TypedDict, closed=True):
    integration_arn: NotRequired[
        "capo_amplifygen3.types.integration_arn.IntegrationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the integration.</p>"""
    environment_arn: NotRequired[
        "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single response.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntegrationConnectionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIntegrationConnectionsRequest:
    out: ListIntegrationConnectionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationArn") is not None:
        out["integration_arn"] = data["IntegrationArn"]
    if data.get("EnvironmentArn") is not None:
        out["environment_arn"] = data["EnvironmentArn"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
