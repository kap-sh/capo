"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetEnvironmentsForNetworkConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.connector_reference_summary_list
    import capo_amplifygen3.types.next_token


class GetEnvironmentsForNetworkConnectorResponse(TypedDict, closed=True):
    connector_references: "capo_amplifygen3.types.connector_reference_summary_list.ConnectorReferenceSummaryList"
    """<p>The environments that use the network connector.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEnvironmentsForNetworkConnectorResponse:
    out: GetEnvironmentsForNetworkConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectorReferences") is not None:
        import capo_amplifygen3.types.connector_reference_summary_list

        out["connector_references"] = (
            capo_amplifygen3.types.connector_reference_summary_list._deserialize_json(
                data["ConnectorReferences"]
            )
        )
    else:
        out["connector_references"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
