"""Generated from Smithy shape ``com.amazonaws.quicksight#ListInboundConnectorApplicationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_application_association_summary_list
    import capo_quicksight.types.status_code2


class ListInboundConnectorApplicationAssociationsResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    application_associations: "capo_quicksight.types.inbound_connector_application_association_summary_list.InboundConnectorApplicationAssociationSummaryList"
    """<p>A list of the access control applications that are associated with the inbound connector.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInboundConnectorApplicationAssociationsResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_quicksight.types.inbound_connector_application_association_summary_list

    out["ApplicationAssociations"] = (
        capo_quicksight.types.inbound_connector_application_association_summary_list.serialize_json(
            value["application_associations"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListInboundConnectorApplicationAssociationsResponse:
    out: ListInboundConnectorApplicationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("ApplicationAssociations") is not None:
        import capo_quicksight.types.inbound_connector_application_association_summary_list

        out["application_associations"] = (
            capo_quicksight.types.inbound_connector_application_association_summary_list.deserialize_json(
                data["ApplicationAssociations"]
            )
        )
    else:
        out["application_associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
