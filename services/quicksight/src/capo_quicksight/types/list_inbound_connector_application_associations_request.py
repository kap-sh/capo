"""Generated from Smithy shape ``com.amazonaws.quicksight#ListInboundConnectorApplicationAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.list_inbound_connector_application_associations_request_max_results_integer
    import capo_quicksight.types.short_restrictive_resource_id


class ListInboundConnectorApplicationAssociationsRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    inbound_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the inbound connector.</p>"""
    max_results: NotRequired[
        "capo_quicksight.types.list_inbound_connector_application_associations_request_max_results_integer.ListInboundConnectorApplicationAssociationsRequestMaxResultsInteger"
    ]
    """<p>The maximum number of results to return. The default is 100.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInboundConnectorApplicationAssociationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListInboundConnectorApplicationAssociationsRequest:
    out: ListInboundConnectorApplicationAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
