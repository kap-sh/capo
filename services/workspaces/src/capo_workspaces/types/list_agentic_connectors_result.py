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
def serialize_aws_json_1_1(value: ListAgenticConnectorsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_summary_page

    out["AgenticConnectorSummaries"] = (
        capo_workspaces.types.agentic_connector_summary_page.serialize_aws_json_1_1(
            value["agentic_connector_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListAgenticConnectorsResult:
    out: ListAgenticConnectorsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorSummaries") is not None:
        import capo_workspaces.types.agentic_connector_summary_page

        out["agentic_connector_summaries"] = (
            capo_workspaces.types.agentic_connector_summary_page.deserialize_aws_json_1_1(
                data["AgenticConnectorSummaries"]
            )
        )
    else:
        out["agentic_connector_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAgenticConnectorsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_summary_page

    out["AgenticConnectorSummaries"] = (
        capo_workspaces.types.agentic_connector_summary_page.serialize_cbor(
            value["agentic_connector_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAgenticConnectorsResult:
    out: ListAgenticConnectorsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorSummaries") is not None:
        import capo_workspaces.types.agentic_connector_summary_page

        out["agentic_connector_summaries"] = (
            capo_workspaces.types.agentic_connector_summary_page.deserialize_cbor(
                data["AgenticConnectorSummaries"]
            )
        )
    else:
        out["agentic_connector_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
