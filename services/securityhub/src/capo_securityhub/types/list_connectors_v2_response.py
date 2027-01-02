"""Generated from Smithy shape ``com.amazonaws.securityhub#ListConnectorsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.connector_summary_list
    import capo_securityhub.types.next_token


class ListConnectorsV2Response(TypedDict, closed=True):
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""
    connectors: NotRequired[
        "capo_securityhub.types.connector_summary_list.ConnectorSummaryList"
    ]
    """<p>An array of connectorV2 summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsV2Response:
    out: ListConnectorsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Connectors") is not None:
        import capo_securityhub.types.connector_summary_list

        out["connectors"] = (
            capo_securityhub.types.connector_summary_list._deserialize_json(
                data["Connectors"]
            )
        )
    return out
