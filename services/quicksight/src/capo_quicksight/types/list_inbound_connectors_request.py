"""Generated from Smithy shape ``com.amazonaws.quicksight#ListInboundConnectorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.inbound_connector_type_filter_list
    import capo_quicksight.types.list_inbound_connectors_request_max_results_integer


class ListInboundConnectorsRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    max_results: NotRequired[
        "capo_quicksight.types.list_inbound_connectors_request_max_results_integer.ListInboundConnectorsRequestMaxResultsInteger"
    ]
    """<p>The maximum number of results to return. The default is 100.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    type: NotRequired[
        "capo_quicksight.types.inbound_connector_type_filter_list.InboundConnectorTypeFilterList"
    ]
    """<p>The inbound connector type to filter by.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInboundConnectorsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListInboundConnectorsRequest:
    out: ListInboundConnectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Type") is not None:
        import capo_quicksight.types.inbound_connector_type_filter_list

        out["type"] = (
            capo_quicksight.types.inbound_connector_type_filter_list.deserialize_json(
                data["Type"]
            )
        )
    return out
