"""Generated from Smithy shape ``com.amazonaws.workspaces#ListAgenticConnectorsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_summary_page
    import capo_workspaces.types.pagination_token


class ListAgenticConnectorsResult(TypedDict, closed=True):
    agentic_connector_summaries: "capo_workspaces.types.agentic_connector_summary_page.AgenticConnectorSummaryPage"
    """<p>The agentic connector summaries.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results, or null if there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAgenticConnectorsResult:
    out: ListAgenticConnectorsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorSummaries") is not None:
        import capo_workspaces.types.agentic_connector_summary_page

        out["agentic_connector_summaries"] = (
            capo_workspaces.types.agentic_connector_summary_page._deserialize_aws_json_1_1(
                data["AgenticConnectorSummaries"]
            )
        )
    else:
        out["agentic_connector_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAgenticConnectorsResult:
    out: ListAgenticConnectorsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorSummaries") is not None:
        import capo_workspaces.types.agentic_connector_summary_page

        out["agentic_connector_summaries"] = (
            capo_workspaces.types.agentic_connector_summary_page._deserialize_cbor(
                data["AgenticConnectorSummaries"]
            )
        )
    else:
        out["agentic_connector_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
